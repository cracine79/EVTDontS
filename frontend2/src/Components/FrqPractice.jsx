import { useCallback, useEffect, useState } from "react"
import { useDispatch, useSelector } from "react-redux"
import { useParams } from "react-router-dom"
import { apiFetch } from "../api"
import { updateTopicProg } from "../Slices/topicProgSlice"
import { updateTopics } from "../Slices/topicsSlice"
import { QuestionFigure } from "./QuestionFigure"
import { GraphBuilder } from "./GraphBuilder"
import { describeGraph, freshState, gradeGraphPart } from "./graphEngine"
import { RewatchPlayer, TopicMovement } from "./ResultsParts"
import { goToVideoPage, splitChapterName, unitStyle } from "./ui"

const mmss = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`
const stripTags = (html) => (html || '').replace(/<[^>]+>/g, '')
// "P_consumer" (or W_min) in FRQ text -> P with a subscript
const Sub = ({ text }) => String(text ?? '').split(/\b([PQWDS])_([A-Za-z0-9]+)\b/).map((piece, i, arr) =>
    i % 3 === 1 ? <span key={i}>{piece}<sub>{arr[i + 1]}</sub></span> : i % 3 === 2 ? null : piece)

// One part after checking: the student's answer, the rubric, examples, and either the AI's score and
// feedback (feedback given) or the student's own earned / not yet choice
const ScorePart = ({ part, answer, earned, feedback, autoFeedback, onScore, onRewatch }) => (
    <li className="panel rounded-2xl p-5 sm:p-6 border-l-8"
        style={{ borderColor: earned === true ? 'var(--u2)' : earned === false ? 'var(--u3)' : 'var(--line)' }}>
        <p className="font-semibold"><span className="unit-text font-extrabold mr-1">({part.label})</span> <Sub text={part.prompt} /></p>
        {part.kind === 'graph' ? (
            <div className={`mt-3 rounded-xl border px-4 py-3 text-sm ${earned ? 'tint-good' : 'tint-bad'}`}>
                <p className="font-extrabold">
                    {earned ? <><i className="fa-solid fa-check text-good-text mr-2"></i>Point earned</>
                        : <><i className="fa-solid fa-xmark text-bad-text mr-2"></i>Point not earned yet</>}
                    <span className="ml-2 font-semibold text-muted">· scored from your graph</span>
                </p>
                {/* feedback HTML comes from graphEngine.js, which escapes everything except <sub> labels */}
                <p className="mt-1" dangerouslySetInnerHTML={{ __html: autoFeedback || '' }}></p>
            </div>
        ) : (
        <div className="mt-3 rounded-xl bg-band px-4 py-3 text-sm">
            <p className="text-xs uppercase tracking-widest font-bold text-muted">Your answer</p>
            <p className="mt-1 whitespace-pre-line">{answer.trim() || <span className="italic text-muted">No answer</span>}</p>
        </div>
        )}
        {feedback && part.kind !== 'graph' && (
            <div className={`mt-3 rounded-xl border px-4 py-3 text-sm ${earned ? 'tint-good' : 'tint-bad'}`}>
                <p className="font-extrabold">
                    {earned ? <><i className="fa-solid fa-check text-good-text mr-2"></i>Point earned</>
                        : <><i className="fa-solid fa-xmark text-bad-text mr-2"></i>Point not earned yet</>}
                </p>
                <p className="mt-1">{feedback}</p>
            </div>
        )}
        <div className="mt-3 grid gap-2 text-sm">
            <p><b>Earns the point:</b> <Sub text={part.rubric} /></p>
            <p className="rounded-xl tint-good border px-4 py-2">
                <i className="fa-solid fa-check text-good-text mr-2"></i><b>Example that earns it:</b> <Sub text={part.sample_full} />
            </p>
            {part.sample_miss && (
                <p className="rounded-xl tint-bad border px-4 py-2">
                    <i className="fa-solid fa-xmark text-bad-text mr-2"></i><b>Example that doesn't:</b> <Sub text={part.sample_miss} />
                </p>
            )}
        </div>
        <div className="mt-4 flex flex-wrap items-center gap-3">
            {!feedback && part.kind !== 'graph' && <>
            <span className="text-sm font-bold">Did your answer earn the point?</span>
            <button type="button" aria-pressed={earned === true} onClick={() => onScore(true)}
                className={`rounded-full border-2 px-4 py-1.5 text-sm font-bold transition ${earned === true ? 'tint-good border-good' : 'border-line hover:border-ink'}`}>
                <i className="fa-solid fa-check mr-1"></i> Yes, I earned it
            </button>
            <button type="button" aria-pressed={earned === false} onClick={() => onScore(false)}
                className={`rounded-full border-2 px-4 py-1.5 text-sm font-bold transition ${earned === false ? 'tint-bad border-bad' : 'border-line hover:border-ink'}`}>
                <i className="fa-solid fa-xmark mr-1"></i> Not yet
            </button>
            </>}
            {part.rewatch && (
                <button type="button" onClick={() => onRewatch(part.rewatch)}
                    className="ml-auto inline-flex items-center gap-2 text-sm font-bold text-link hover:underline">
                    <i className="fa-solid fa-play text-xs"></i> Rewatch ({mmss(part.rewatch.start)})
                </button>
            )}
        </div>
    </li>
)

const signupUrl = () => `/app/signup?next=${encodeURIComponent(window.location.pathname)}`

// For logged-out visitors: what a free account adds (AI scoring with feedback)
const AiScoringCallout = ({ compact }) => (
    <div className={`rounded-2xl border-2 border-accent bg-band ${compact ? 'p-4' : 'p-5 sm:p-6'} flex flex-col sm:flex-row sm:items-center gap-4`}>
        <i className="fa-solid fa-wand-magic-sparkles text-2xl text-accent-text hidden sm:block"></i>
        <div className="flex-1">
            <p className="font-extrabold">Want your answers scored for you?</p>
            <p className="mt-1 text-sm">
                Registered students get every FRQ scored automatically, with AP-style feedback on each part
                and their scores saved to track topic mastery. It's free.
            </p>
        </div>
        <a href={signupUrl()} className="btn-primary px-5 py-2.5 whitespace-nowrap">Sign up free</a>
    </div>
)

export const FrqPractice = () => {
    const { chapterslug } = useParams()
    const dispatch = useDispatch()
    const loggedIn = useSelector((state) => !!state.user.username)

    const [data, setData] = useState(null)       // {chapter, frqs}
    const [error, setError] = useState(null)
    const [index, setIndex] = useState(0)        // which FRQ
    const [answers, setAnswers] = useState({})   // part id -> text
    const [checking, setChecking] = useState(false)
    const [scores, setScores] = useState({})     // part id -> true/false
    const [saved, setSaved] = useState(null)     // {topicIds} after saving, or {local:true} when logged out
    const [saving, setSaving] = useState(false)
    const [quota, setQuota] = useState(null)     // AI scoring left today (logged in only)
    const [feedback, setFeedback] = useState({}) // part id -> AI feedback (empty when self-scored)
    const [grading, setGrading] = useState(false)
    const [notice, setNotice] = useState(null)   // why AI scoring didn't happen
    const [graphState, setGraphState] = useState(null)   // the student's graph (graph FRQs)
    const [autoFeedback, setAutoFeedback] = useState({}) // part id -> graph builder feedback (HTML)
    const [showExample, setShowExample] = useState(false)
    const [clip, setClip] = useState(null)
    const closeClip = useCallback(() => setClip(null), [])

    useEffect(() => {
        apiFetch(`/api/frq/chapter/${encodeURIComponent(chapterslug)}`)
            .then((r) => r.json()).then(setData)
            .catch(() => setError("We couldn't load these FRQs. Please try again."))
    }, [chapterslug])

    useEffect(() => {
        if (!loggedIn) return
        apiFetch('/api/frq/quota').then((r) => r.json()).then(setQuota).catch(() => setQuota(null))
    }, [loggedIn])

    const reset = (i) => {
        setIndex(i); setAnswers({}); setChecking(false); setScores({}); setSaved(null); setFeedback({}); setNotice(null)
        setGraphState(null); setAutoFeedback({}); setShowExample(false)
        window.scrollTo(0, 0)
    }

    if (error) return <div className="pt-32 pb-32 text-center text-xl">{error}</div>
    if (!data) return <div className="pt-32 pb-32 text-center text-xl">Loading FRQs...</div>

    const { chapter, frqs } = data
    const [num, title] = splitChapterName(chapter.name)
    if (!frqs.length) {
        return (
            <div className="pt-32 pb-32 text-center">
                <p className="text-xl">There are no FRQs for {num} yet.</p>
                <button type="button" className="btn-secondary mt-6 px-6 py-2.5" onClick={() => goToVideoPage(chapter)}>Back to the video</button>
            </div>
        )
    }

    const frq = frqs[index]
    const graphParts = frq.parts.filter((p) => p.kind === 'graph')
    const myGraph = () => graphState || (frq.graph ? freshState(frq.graph) : null)
    // Score the graph parts by rule (instant, no AI). Returns {part id: {earned, feedback}}.
    const scoreGraph = () => {
        const out = {}
        for (const p of graphParts) out[p.id] = gradeGraphPart(frq.graph, myGraph(), p.check)
        setAutoFeedback(Object.fromEntries(Object.entries(out).map(([id, r]) => [id, r.feedback])))
        return out
    }
    const startChecking = () => {
        const g = scoreGraph()
        setScores(Object.fromEntries(Object.entries(g).map(([id, r]) => [id, r.earned])))
        setShowExample(false); setChecking(true); window.scrollTo(0, 0)
    }
    const allScored = frq.parts.every((p) => typeof scores[p.id] === 'boolean')
    const points = frq.parts.filter((p) => scores[p.id] === true).length
    const isLast = index === frqs.length - 1

    const save = async () => {
        if (!loggedIn) { setSaved({ local: true }); return }
        setSaving(true)
        try {
            const res = await apiFetch('/api/frq/attempts', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    frq_id: frq.id,
                    parts: frq.parts.map((p) => p.kind === 'graph'
                        ? { part_id: p.id, answer: describeGraph(frq.graph, myGraph()), earned: scores[p.id], feedback: stripTags(autoFeedback[p.id]) }
                        : { part_id: p.id, answer: answers[p.id] || '', earned: scores[p.id] }),
                }),
            })
            showResults(await res.json())
        } catch {
            setSaved({ failed: true })
        } finally {
            setSaving(false)
        }
    }

    const showResults = (out) => {
        dispatch(updateTopicProg(out.topic_progress))
        dispatch(updateTopics(out.topics))
        setSaved({ topicIds: Object.keys(out.topic_progress) })
    }

    const aiReady = loggedIn && quota?.available
    const quotaNote = !loggedIn ? null
        : !quota ? null
        : quota.available ? `AI scoring: ${quota.remaining_today} of ${quota.daily_limit} left today`
        : quota.reason === 'daily_limit' ? `You've used today's ${quota.daily_limit} AI scorings. Score this one yourself, or come back tomorrow.`
        : 'AI scoring is taking a break right now. You can score this one yourself.'

    const getScored = async () => {
        setGrading(true); setNotice(null)
        const g = scoreGraph()
        setScores(Object.fromEntries(Object.entries(g).map(([id, r]) => [id, r.earned])))
        try {
            const res = await apiFetch('/api/frq/grade', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    frq_id: frq.id, answers,
                    ...(frq.graph ? {
                        graph_results: Object.fromEntries(Object.entries(g).map(([id, r]) => [id, { earned: r.earned, feedback: stripTags(r.feedback) }])),
                        graph_summary: describeGraph(frq.graph, myGraph()),
                    } : {}),
                }),
            })
            const out = await res.json()
            setScores(Object.fromEntries(Object.entries(out.parts).map(([id, r]) => [id, r.earned])))
            const graphIds = new Set(graphParts.map((p) => String(p.id)))
            setFeedback(Object.fromEntries(Object.entries(out.parts).filter(([id]) => !graphIds.has(id)).map(([id, r]) => [id, r.feedback])))
            setQuota(out.quota)
            showResults(out)
        } catch (e) {
            // Scoring failed or the limit was reached: fall back to scoring it yourself
            const m = /Status:\s*\d+\s*-\s*(.+)$/.exec(e.message || '')
            setNotice(m ? m[1] : "We couldn't score this right now. You can score it yourself instead.")
            apiFetch('/api/frq/quota').then((r) => r.json()).then(setQuota).catch(() => {})
        } finally {
            setGrading(false); setShowExample(false); setChecking(true); window.scrollTo(0, 0)
        }
    }
    const scoredByAi = Object.keys(feedback).length > 0

    return (
        <div className="pt-24 sm:pt-28 pb-16 px-5 sm:px-10" style={unitStyle(null)}>
            {clip && <RewatchPlayer clip={clip} onClose={closeClip} />}
            <div className="max-w-4xl mx-auto">
                <section className="panel rounded-3xl p-6 sm:p-10 border-t-8 unit-border">
                    <p className="uppercase tracking-widest text-sm font-bold unit-text">FRQ practice · {num} {title}</p>
                    <h1 className="mt-2 text-3xl sm:text-4xl font-extrabold leading-tight">
                        FRQ {index + 1} of {frqs.length}: {frq.title}
                    </h1>
                    <p className="mt-2 text-sm text-muted">
                        {frq.parts.length} parts, 1 point each. Answer every part like you would on the AP exam: show your work and explain.
                    </p>
                    <p className="mt-5 text-lg leading-relaxed"><Sub text={frq.stem} /></p>
                    {frq.figure && <QuestionFigure question={frq} className="max-w-md mt-4" />}
                    {frq.graph && (
                        <div className="mt-6">
                            {!checking && <p className="mb-3 text-sm font-bold">Answer the graph parts on this graph.</p>}
                            <GraphBuilder setup={frq.graph} value={graphState} onChange={setGraphState}
                                readOnly={checking} showExample={showExample} />
                            {checking && frq.graph.example && (
                                <div className="mt-3 flex flex-wrap items-center gap-3 text-sm">
                                    {showExample && <span className="font-bold">Showing an example answer.</span>}
                                    <button type="button" className="btn-secondary px-4 py-1.5" onClick={() => setShowExample(!showExample)}>
                                        {showExample ? 'Back to my graph' : 'Show an example answer'}
                                    </button>
                                </div>
                            )}
                        </div>
                    )}
                </section>

                {!checking ? (
                    <>
                        <ol className="mt-6 space-y-5">
                            {frq.parts.map((p) => (
                                <li key={p.id} className="panel rounded-2xl p-5 sm:p-6">
                                    <label htmlFor={`part-${p.id}`} className="font-semibold block">
                                        <span className="unit-text font-extrabold mr-1">({p.label})</span> <Sub text={p.prompt} />
                                    </label>
                                    {p.kind === 'graph' ? (
                                        <p className="mt-2 text-sm text-muted"><i className="fa-solid fa-chart-line mr-2"></i>Answer this part on the graph above.</p>
                                    ) : (
                                    <textarea id={`part-${p.id}`} className="field mt-3 h-28 resize-y" maxLength={3000}
                                        value={answers[p.id] || ''} placeholder="Your answer"
                                        onChange={(e) => setAnswers({ ...answers, [p.id]: e.target.value })}></textarea>
                                    )}
                                </li>
                            ))}
                        </ol>
                        {!loggedIn && <div className="mt-8"><AiScoringCallout /></div>}
                        <div className="mt-8 flex flex-col sm:flex-row gap-4 justify-center">
                            {aiReady ? (
                                <>
                                    <button type="button" className="btn-primary text-lg px-8 py-3" disabled={grading ||
                                        !(frq.graph || frq.parts.some((p) => (answers[p.id] || '').trim()))} onClick={getScored}>
                                        {grading ? <><i className="fa-solid fa-spinner fa-spin"></i> Scoring your answers...</>
                                            : <><i className="fa-solid fa-wand-magic-sparkles"></i> Get scored</>}
                                    </button>
                                    <button type="button" className="btn-secondary text-lg px-8 py-2.5" disabled={grading}
                                        onClick={startChecking}>Score it myself</button>
                                </>
                            ) : (
                                <button type="button" className="btn-primary text-lg px-8 py-3"
                                    onClick={startChecking}>
                                    <i className="fa-solid fa-clipboard-check"></i> Check my answers
                                </button>
                            )}
                        </div>
                        <p className="mt-4 text-center text-sm text-muted">
                            {loggedIn && quotaNote}
                            {' '}<button type="button" className="font-bold text-link hover:underline" onClick={() => goToVideoPage(chapter)}>Back to the video</button>
                        </p>
                    </>
                ) : (
                    <>
                        {notice && <p className="mt-6 rounded-2xl tint-bad border p-4 text-sm">{notice}</p>}
                        <p className="mt-6 panel rounded-2xl p-5 border-l-8 unit-border">
                            {scoredByAi ? <>
                                Scored with the AP rubric: each part earns its point only if it matches the <b>Earns the point</b> line.
                                Read the feedback on any point you missed, then rewatch that part of the video.
                            </> : <>
                                Score yourself like an AP reader would: a part earns its point only if your answer matches the
                                <b> Earns the point</b> line. Be strict. It's how you find out what to fix before the exam.
                            </>}
                        </p>
                        {!loggedIn && <div className="mt-4"><AiScoringCallout compact /></div>}
                        <ol className="mt-5 space-y-5">
                            {frq.parts.map((p) => (
                                <ScorePart key={p.id} part={p} answer={answers[p.id] || ''} earned={scores[p.id]} feedback={feedback[p.id]}
                                    autoFeedback={autoFeedback[p.id]}
                                    onScore={(v) => { setScores({ ...scores, [p.id]: v }); setSaved(null) }} onRewatch={setClip} />
                            ))}
                        </ol>

                        {!saved ? (
                            <div className="mt-8 flex flex-col sm:flex-row gap-4 justify-center">
                                <button type="button" className="btn-primary text-lg px-8 py-3" disabled={!allScored || saving} onClick={save}>
                                    {saving ? 'Saving...' : allScored ? `Done: ${points} of ${frq.parts.length} points` : 'Score every part to finish'}
                                </button>
                                <button type="button" className="btn-secondary text-lg px-8 py-2.5" onClick={() => { setShowExample(false); setChecking(false) }}>Edit my answers</button>
                            </div>
                        ) : (
                            <section className="mt-8 panel rounded-3xl p-6 sm:p-8 border-t-8 unit-border text-center">
                                <p className="text-4xl font-black">{points} of {frq.parts.length} points</p>
                                {saved.local && (
                                    <p className="mt-3 text-muted">
                                        <a className="font-bold text-link hover:underline" href={signupUrl()}>Sign up free</a> to get your FRQs scored automatically with feedback, and to save your scores.
                                    </p>
                                )}
                                {saved.failed && <p className="mt-3 text-bad-text">We couldn't save this score. Check your connection and try again.</p>}
                                <div className="mt-6 flex flex-col sm:flex-row gap-4 justify-center">
                                    {!isLast && (
                                        <button type="button" className="btn-primary text-lg px-8 py-3" onClick={() => reset(index + 1)}>
                                            Next FRQ <i className="fa-solid fa-arrow-right"></i>
                                        </button>
                                    )}
                                    <button type="button" className="btn-secondary text-lg px-8 py-2.5" onClick={() => reset(index)}>Try this FRQ again</button>
                                    <button type="button" className={`${isLast ? 'btn-primary py-3' : 'btn-secondary py-2.5'} text-lg px-8`} onClick={() => goToVideoPage(chapter)}>Back to the video</button>
                                </div>
                            </section>
                        )}
                        {saved?.topicIds && <TopicMovement topicIds={saved.topicIds} />}
                    </>
                )}
            </div>
        </div>
    )
}

// React wrapper around the graph builder (graphEngine.js). The builder draws and handles input itself;
// this component mounts it, passes edits up through onChange, and switches it to read-only after checking.
// showExample swaps in the FRQ's example answer (read-only) without losing the student's own graph.
import { useEffect, useRef } from "react"
import { mountBuilder } from "./graphEngine"

export const GraphBuilder = ({ setup, value, onChange, readOnly = false, showExample = false }) => {
    const rootRef = useRef(null)
    const api = useRef(null)
    const latest = useRef({ value, onChange })
    latest.current = { value, onChange }

    useEffect(() => {
        api.current = mountBuilder(rootRef.current, setup, {
            initial: latest.current.value,
            onChange: (s) => latest.current.onChange && latest.current.onChange(s),
        })
        return () => { api.current?.destroy(); api.current = null }
    }, [setup])

    useEffect(() => {
        if (!api.current) return
        api.current.setState(showExample ? setup.example : latest.current.value)
        api.current.setReadOnly(readOnly || showExample)
    }, [readOnly, showExample, setup])

    return <div ref={rootRef} className="gb" />
}

export default GraphBuilder

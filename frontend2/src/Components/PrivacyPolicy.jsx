import { useEffect } from "react"
import { useNavigate } from "react-router-dom"
export const PrivacyPolicy = () => {
    const navigate = useNavigate()
    useEffect(()=>{
        scrollTo(0,0)
    }, [])
    return(<>
        <div className='w-full flex flex-col  items-center  mt-28'>
            <div className='sm:w-1/2 w-5/6 flex flex-col  items-center'>
                <div className='mt-12 text-4xl font-bold'>Privacy Policy</div>
                <div className='mt-2 '>Effective December 4, 2026</div>
            </div>
          
            <div className='sm:w-5/12 w-5/6 mb-20'>
                <div className='my-4'>
                    At Economics Videos That Don't Suck ("we", "our", "us"), we are committed to protecting your privacy. This Privacy Policy explains how we collect, use, and share information about you when you visit our website www.economicsvideos.com (the "Site").
                </div>
                <div>
                By using our Site, you consent to the practices outlined in this Privacy Policy. If you do not agree with this policy, please do not use our Site.
                </div>

                <div className='text-2xl mt-6'>1. Information We Collect</div>
                <div className='mt-4'>We collect the following types of information when you visit our Site:</div>
                <ul className='list-disc ml-8'>
                    <li className='my-2'><span className='font-bold'>Personal Information</span>: This includes information that you provide directly to us, such as your name, email address, and any other information you submit through contact forms, newsletters, or account registration.</li>
                    <li><span className='font-bold'>Usage Data</span>: We automatically collect limited information about how the Site is used, such as pages visited, the referring website, browser and device type, and approximate country. We use a privacy-friendly analytics service that does not use cookies and does not track you across other websites. When you are logged in, we also record the questions you answer, your quiz scores, and your free-response (FRQ) answers and scores so we can show you your progress and feedback.</li>
                    <li className='my-2'><span className='font-bold'>Cookies and Local Storage</span>: We do not use advertising or tracking cookies. When you log in, we store a login token in your browser's local storage to keep you signed in, and we remember small preferences, such as whether you have seen the dashboard tutorial. These are needed for the Site to work and are not used to track you. You can clear them at any time through your browser settings; doing so will log you out.</li>
                    <li><span className='font-bold'>Embedded Videos</span>: Some pages include YouTube videos, which we load in YouTube's privacy-enhanced mode. YouTube does not store information about you from our pages unless you play a video. Once you play one, YouTube's own privacy policy applies.</li>
               </ul>

               <div className='text-2xl mt-8'>2. How We Use Your Information</div>
                <div className='mt-4'>We use the information we collect to:</div>
                <ul className='list-disc ml-8'>
                    <li className='my-2'>Provide and improve our services and website.</li>
                    <li>Communicate with you, including sending newsletters, updates, or marketing materials if you’ve opted-in.</li>
                    <li className='my-2'>Score your free-response answers and give you feedback, when you ask us to.</li>
                    <li>Respond to your inquiries or feedback.</li>
                    <li className='my-2'>Analyze usage patterns to improve our content and features.</li>
                    <li>Comply with legal obligations, prevent fraud, and ensure the security of the Site.</li>
                </ul>

                <div className='text-2xl mt-8'>3.  Sharing Your Information</div>
                <div className='mt-4'>We do not sell or rent your personal information to third parties. We may share your information with trusted third-party service providers who assist us in operating the Site, conducting our business, or servicing you. These third parties are required to maintain the confidentiality of your information and use it only for the purposes specified by us.</div>
                <div className='text-xl font-bold mt-6'>AI scoring of free-response answers</div>
                <div className='mt-2'>When a logged-in student chooses "Get scored" on an FRQ, we send the question and the text of their answers to Anthropic, the company that makes the Claude AI model, so it can score each part and write feedback. We send only the question and the answers: not your name, email address or username. Anthropic processes this text for us under its commercial terms and does not use it to train its AI models. Scores and feedback are saved to your account like quiz results.</div>
                <div className='my-2'>AI scoring only happens when you ask for it. If you score an FRQ yourself, or use the Site without logging in, your answers are not sent to any AI service. Please don't include personal information in your answers.</div>
                <div className='my-2'>We may also share your information if required by law or if we believe that such action is necessary to protect our rights, your safety, or the safety of others.</div>
              
                <div className='text-2xl mt-8'>4.  Your Rights and Choices</div>
                <div className='mt-4'>Depending on your location, you may have certain rights regarding the personal information we collect, including:</div>
                <ul className='list-disc ml-8'>
                    <li className='my-2'><span className='font-bold'>Access</span>: You can request a copy of the personal information we have about you.</li>
                    <li><span className='font-bold'>Correction</span>: You can update or correct any inaccurate personal information.</li>
                    <li className='my-2'><span className='font-bold'>Deletion</span>: You can request the deletion of your personal information, subject to legal exceptions.</li>
                    <li><span className='font-bold'>Opt-out</span>: You can opt out of receiving marketing communications from us by following the unsubscribe instructions in our emails or contacting us directly.</li>
                </ul>

                <div className='text-2xl mt-8'>5. Data Security</div>
                <div className='mt-4'>We implement reasonable administrative, technical, and physical security measures to protect your personal information from unauthorized access, use, or disclosure. However, no data transmission over the internet is 100% secure, and we cannot guarantee the security of information sent to or from our Site.</div>
              
                <div className='text-2xl mt-8'>6.  Third-Party Links</div>
                <div className='mt-4'>Our Site may contain links to third-party websites. These third-party sites have their own privacy policies, and we are not responsible for their practices. We encourage you to review the privacy policies of any third-party websites you visit.</div>
                
                <div className='text-2xl mt-8'>7. Children's Privacy</div>
                <div className='mt-4'>Our Site is not intended for children under the age of 13. We do not knowingly collect personal information from children. If we become aware that we have inadvertently collected personal information from a child under 13, we will take steps to delete that information as soon as possible.</div>
            
                <div className='text-2xl mt-8'>8. Changes to This Privacy Policy</div>
                <div className='mt-4'>We may update this Privacy Policy from time to time. When we do, we will post the updated policy on this page and revise the “Effective Date” at the top. We encourage you to review this policy periodically for any changes. Your continued use of the Site after changes to the Privacy Policy will be considered acceptance of those changes.</div>


                <div className='text-2xl mt-8'>9.  Contact Us</div>
                <div className='mt-4'>For more information, please <span className='font-bold text-link hover:cursor-pointer' onClick = {()=>navigate('/contactus')}>Contact Us Here</span></div>

            </div>
       
        </div>
    </>)
}
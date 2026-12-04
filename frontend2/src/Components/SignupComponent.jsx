import { useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { closeSignupModal } from '../Slices/modalSlice';
import { IoMdClose } from 'react-icons/io';
import { useNavigate } from 'react-router-dom';
import { friendlyAuthError } from './routes';
import { signupUser } from '../Slices/userActions';
import { BsFillEyeFill, BsFillEyeSlashFill } from "react-icons/bs";
import { PASSWORD_HINT, PASSWORD_PATTERN, PasswordChecklist } from "./PasswordRules";

const SignupComponent = ({ onClose }) => {
  const showModal= useSelector(state=>(state.modal.isSignupOpen))
  const dispatch = useDispatch();
  const quizData = useSelector((state)=>state.modal.sourceData)
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [username, setUsername] = useState('')
  const navigate = useNavigate()
  const [showPassword, setShowPassword] = useState(false);
  const [errorMessage, setErrorMessage] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault(); 
    if (submitting) return
    setSubmitting(true)
    setErrorMessage('')
    const result = await dispatch(signupUser(username, email, password, quizData))
    setSubmitting(false)
    if(result.error){
      // Stay in the box so they can fix the problem (e.g. username taken)
      setErrorMessage(friendlyAuthError(result.error, "Something went wrong signing up. Please try again."))
    } else {
      dispatch(closeSignupModal())
      navigate('/getstarted')
    }
  };

  const handleClose = ()=>{
    dispatch(closeSignupModal())
    if (onClose) onClose()   // e.g. /app/signup sends the visitor back to the page they came from
  }

  return (
    <div
      className="
        justify-center
        items-center
        flex
        overflow-x-hidden
        overflow-y-auto
        fixed
        inset-0
        z-50
        outline-none
        focus:outline-none
        bg-neutral-800/70
      "
    >
      <div
        className={`
          translate
          relative
          w-full
          md:w-4/6
          lg:w-3/6
          xl:w-2/5
          my-6
          mx-auto
          h-full
          lg:h-auto
          md:h-auto
          flex
          justify-center
          items-center
        `}
      >
        <div
          className={`
            translate
            h-full
            lg:h-auto
            md:h-auto
            border-0
            rounded-lg
            shadow-lg
            relative
            flex
            flex-col
            w-full
            bg-surface
            text-ink
            outline-none
            focus:outline-none
             transition-transform
            duration-300
            z-30
              ${showModal ? 'translate-y-0 opacity-100' : 'translate-y-full opacity-0'}
          `}
        >
          <div className='"w-full mb-5 relative'>
          <button
										onClick={handleClose}
										className="
											p-1
											border-0
											hover:opacity-70
											transition
											absolute
											right-3
                      top-2
										"
									>
										<IoMdClose size={18}/>
						</button>
            <form className="flex flex-col justify-center items-center"onSubmit={handleSubmit}>
              <div className="text-lg md:mt-5 mt-28 px-6 text-center">Sign Up to Access Quizzes, Track Progress, and More!</div>
              {quizData && <div>Your progress from this quiz will be saved!</div>}
              <input
                className='
                            p-2
                            w-4/5
                            border-2
                            border-line
                            bg-surface
                            text-ink
                            rounded-lg
                            my-5
                        '
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="Email"
              />
              <input
                className='
                            p-2
                            w-4/5
                            border-2
                            border-line
                            bg-surface
                            text-ink
                            rounded-lg
                            my-5
                        '
                type="text"
                id="username"
                name="username"
                required
                pattern="[A-Za-z0-9_]{3,15}" 
                title="Username must be 3-15 characters long and can only contain letters, numbers, and underscores."
                maxLength="15"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="Username"
              />
              <div className='relative w-4/5'>

              <input
                className='
                p-2
                w-full
                border-2
                border-line
                            bg-surface
                            text-ink
                            rounded-lg
                my-5'
                type={showPassword ? "text" : "password"}
                id="password"
                name="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Password"
                required
                minLength="8"
                maxLength="20"
                pattern={PASSWORD_PATTERN}
                title={PASSWORD_HINT}
                aria-describedby="password-rules"
              />
              
              <button type="button" className="absolute inset-y-0 right-3  flex items-center" onClick = {()=>setShowPassword((prev)=>!prev)}> {showPassword ? <BsFillEyeSlashFill className="text-muted"  size={24}/> : <BsFillEyeFill className="text-muted" size={24} />} </button>
            </div>
              <PasswordChecklist password={password} className="w-4/5 -mt-3" />
              {errorMessage && <p className='mt-3 mx-8 text-sm text-bad-text text-center' role='alert'>{errorMessage}</p>}
              <button type="submit" className='mt-4 mb-4 btn-primary px-8 py-2.5' disabled={submitting}>{submitting ? 'Signing up…' : 'Sign Up'}</button>
            </form>
          </div>
        </div>
      </div>
    </div>
  );
}
export default SignupComponent;

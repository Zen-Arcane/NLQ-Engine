import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  Github, 
  Mail, 
  Lock, 
  ArrowRight, 
  ShieldCheck, 
  Sparkles,
  Chrome
} from 'lucide-react';
import { motion } from 'framer-motion';
import type { LoginPayload } from "@/types/auth";
import { loginUser } from "@/services/authService";

export default function LoginPage() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');

  const payload: LoginPayload = {
    username: username,
    password: password,
  };

  const [toast, setToast] = useState<{
    type: "success" | "error";
    message: string;
    } | null>(null);
    
    const navigate = useNavigate()

  const handleSubmit = async(e: React.SyntheticEvent<HTMLFormElement>) => {

    e.preventDefault();
   try {
       const res =await loginUser(payload);

      localStorage.setItem("username",res.data.response.data.username);
      localStorage.setItem("email",res.data.response.data.email);    
   
        setToast({
        type: "success",
        message: "Logged In Success",
        });
   
        setTimeout(() => {
        setToast(null);
        }, 1500);
   
        setTimeout(() => {
          navigate("/chat");
        }, 500);
      } catch (err) {
       console.error(err);
       setToast({ type: "error", message: "Login failed." });
     }
    

  };

  return (

    <>
    {toast && (
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            className={`fixed top-6 right-6 z-[9999] px-4 py-3 rounded-xl shadow-xl text-sm font-semibold
              ${
                toast.type === "success"
                  ? "bg-green-500 text-white"
                  : "bg-red-500 text-white"
              }`}
          >
            {toast.message}
          </motion.div>
        )}
    <div className="min-h-screen w-full flex bg-white font-sans text-slate-900 overflow-hidden">
      
      {/* --- LEFT SIDE: Branding (Hidden on Mobile) --- */}
      <div className="hidden lg:flex w-1/2 bg-slate-900 relative items-center justify-center p-12 overflow-hidden">
        {/* Animated Background Decoration */}
        <div className="absolute top-0 left-0 w-full h-full opacity-20">
          <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] rounded-full bg-indigo-500 blur-[120px]" />
          <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] rounded-full bg-blue-500 blur-[120px]" />
        </div>

        {/* Dots Pattern */}
        <div className="absolute inset-0 opacity-[0.15]" style={{ backgroundImage: 'radial-gradient(#fff 1px, transparent 1px)', backgroundSize: '30px 30px' }} />

        <div className="relative z-10 max-w-md">
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
            className="flex items-center gap-3 mb-8"
          >
            <div className="w-12 h-12 bg-indigo-500 rounded-2xl flex items-center justify-center shadow-lg shadow-indigo-500/40">
              <ShieldCheck className="text-white" size={28} />
            </div>
            <span className="text-2xl font-bold text-white tracking-tight">NLQ Engine</span>
          </motion.div>

          <motion.h1 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.2 }}
            className="text-4xl font-bold text-white leading-tight mb-6"
          >
            Empower your workflow with <span className="text-indigo-400">next-gen intelligence.</span>
          </motion.h1>

          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.4 }}
            className="space-y-6"
          >
            <div className="flex items-start gap-4">
              <div className="mt-1 p-1 bg-white/10 rounded-lg text-indigo-400"><Sparkles size={18} /></div>
              <p className="text-slate-400 text-sm leading-relaxed">Context-aware AI responses optimized for your business logic.</p>
            </div>
            <div className="flex items-start gap-4">
              <div className="mt-1 p-1 bg-white/10 rounded-lg text-indigo-400"><ShieldCheck size={18} /></div>
              <p className="text-slate-400 text-sm leading-relaxed">Enterprise-grade security and data encryption protocols.</p>
            </div>
          </motion.div>
        </div>
      </div>

      {/* --- RIGHT SIDE: Login Form --- */}
      <div className="flex-1 flex flex-col items-center justify-center p-6 sm:p-12 lg:p-20 bg-slate-50/50">
        
        <motion.div 
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          className="w-full max-w-sm"
        >
          {/* Logo (Mobile Only) */}
          <div className="lg:hidden flex items-center gap-2 mb-8 justify-center">
             <div className="w-10 h-10 bg-indigo-600 rounded-xl flex items-center justify-center shadow-lg">
                <ShieldCheck className="text-white" size={22} />
             </div>
             <span className="text-xl font-bold text-slate-900 tracking-tight">NLQ Engine</span>
          </div>

          <div className="text-center lg:text-left mb-10">
            <h2 className="text-2xl font-bold text-slate-900 mb-2">Welcome Back</h2>
            <p className="text-slate-500 text-sm font-medium">Please enter your details to sign in.</p>
          </div>

          {/* Social Logins
          <div className="flex flex-col gap-3 mb-8">
            <button className="flex items-center justify-center gap-3 w-full py-2.5 px-4 rounded-xl bg-white border border-slate-200 hover:bg-slate-50 transition-all font-semibold text-slate-700 shadow-sm active:scale-[0.98]">
              <Chrome size={18} className="text-slate-500" />
              <span className="text-sm">Continue with Google</span>
            </button>
            <button className="flex items-center justify-center gap-3 w-full py-2.5 px-4 rounded-xl bg-slate-900 hover:bg-slate-800 transition-all font-semibold text-white shadow-md active:scale-[0.98]">
              <Github size={18} />
              <span className="text-sm">Continue with GitHub</span>
            </button>
          </div>

          <div className="relative mb-8 text-center">
            <hr className="border-slate-200" />
            <span className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-[#fafbfc] px-4 text-xs font-bold text-slate-400 uppercase tracking-widest">
              Or with email
            </span>
          </div> */}

          {/* Form */}
          <form onSubmit={handleSubmit} className="space-y-5">
            <div>
              <label className="block text-xs font-bold text-slate-500 uppercase tracking-wider mb-2 px-1">Email Address</label>
              <div className="relative group">
                <Mail size={18} className="absolute left-3.5 top-3.5 text-slate-400 group-focus-within:text-indigo-500 transition-colors" />
                <input 
                  type="text" 
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                  placeholder="E-mail or Username" 
                  className="w-full bg-white border border-slate-200 rounded-xl py-3 pl-11 pr-4 focus:ring-4 focus:ring-indigo-500/5 focus:border-indigo-500 outline-none transition-all text-sm font-medium text-slate-700"
                  required
                />
              </div>
            </div>

            <div>
              <div className="flex justify-between mb-2 px-1">
                <label className="block text-xs font-bold text-slate-500 uppercase tracking-wider">Password</label>
                <a href="#" className="text-xs font-bold text-indigo-600 hover:text-indigo-700 transition-colors">Forgot Password?</a>
              </div>
              <div className="relative group">
                <Lock size={18} className="absolute left-3.5 top-3.5 text-slate-400 group-focus-within:text-indigo-500 transition-colors" />
                <input 
                  type="password" 
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="••••••••" 
                  className="w-full bg-white border border-slate-200 rounded-xl py-3 pl-11 pr-4 focus:ring-4 focus:ring-indigo-500/5 focus:border-indigo-500 outline-none transition-all text-sm font-medium text-slate-700"
                  required
                />
              </div>
            </div>

            <button 
              type="submit"
              className="w-full bg-indigo-600 py-3.5 rounded-xl text-white font-bold text-sm shadow-xl shadow-indigo-200 hover:bg-indigo-700 hover:shadow-indigo-300 transition-all active:scale-[0.98] flex items-center justify-center gap-2 group"
            >
              Sign In to Account
              <ArrowRight size={18} className="group-hover:translate-x-0.5 transition-transform" />
            </button>
          </form>

          <p className="mt-8 text-center text-sm font-medium text-slate-500">
            New here? <a href="/register" className="text-indigo-600 hover:underline"><b>Create a free account</b></a>
          </p>
        </motion.div>
      </div>
    </div>
    </>
  );
}
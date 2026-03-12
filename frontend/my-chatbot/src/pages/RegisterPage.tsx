import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  Github, 
  Mail, 
  Lock, 
  ArrowRight, 
  ShieldCheck, 
  User, 
  CheckCircle2, 
  Chrome,
  Eye,
  EyeOff
} from 'lucide-react';
import { motion } from 'framer-motion';

import type { RegisterPayload } from "@/types/auth";
import { registerUser } from "@/services/authService";

export default function RegisterPage() {

  const navigate = useNavigate()

  const [toast, setToast] = useState<{
  type: "success" | "error";
  message: string;
  } | null>(null);

  const [formData, setFormData] = useState({ name: '', email: '', password: '',username: '',role:''});
  const [showPassword, setShowPassword] = useState(false);


const payload: RegisterPayload = {
  name: formData.name,
  username: formData.username,
  role:formData.role,
  email: formData.email,
  password: formData.password,
};

  const password = formData.password;

  const MIN_LENGTH = 8;
  const STRONG_LENGTH = 12;
  const MAX_LENGTH = 20;

  const hasLetter = /[A-Za-z]/.test(password);
  const hasNumber = /\d/.test(password);
  const hasSpecial = /[!@#$%^&*(),.?":{}|<>]/.test(password);

  let passwordStrength;

  if (password.length > MAX_LENGTH) {
    passwordStrength = "Too Long";
  } else if (
    password.length >= STRONG_LENGTH &&
    hasLetter &&
    hasNumber &&
    hasSpecial
  ) {
    passwordStrength = "Strong";
  } else if (
    password.length >= MIN_LENGTH &&
    hasLetter &&
    hasNumber
  ) {
    passwordStrength = "Medium";
  } else {
    passwordStrength = "Weak";
  }
  const strengthColor = passwordStrength === 'Strong' ? 'bg-green-500' : passwordStrength === 'Medium' ? 'bg-amber-500' : 'bg-red-400';

 const register = async () => {
  if (
    !formData.name.trim() ||
    !formData.username.trim() ||
    !formData.email.trim() ||
    !formData.password.trim() ||
    !formData.role.trim()
  ) {
    setToast({ type: "error", message: "Please fill all fields." });
    return;
  }

  if (passwordStrength === "Weak" || passwordStrength === "Too Long") {
    setToast({ type: "error", message: "Choose a stronger password." });
    return;
  }

  try {
    await registerUser(payload);

   setToast({
    type: "success",
    message: "Account created successfully 🎉",
  });

  setTimeout(() => {
  setToast(null);
  }, 1500);

  setTimeout(() => {
   navigate("/");
  }, 500);
  } catch (err) {
    console.error(err);
    setToast({ type: "error", message: "Registration failed." });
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
    <div className="min-h-screen w-full flex bg-white font-sans text-slate-900 overflow-visible">
      
        
      {/* --- LEFT SIDE: Branding (Mirrored from Login) --- */}
      <div className="hidden lg:flex w-1/2 bg-slate-900 relative items-center justify-center p-12">
        <div className="absolute top-0 left-0 w-full h-full opacity-20">
          <div className="absolute top-[-10%] right-[-10%] w-[45%] h-[45%] rounded-full bg-indigo-600 blur-[120px]" />
          <div className="absolute bottom-[-10%] left-[-10%] w-[45%] h-[45%] rounded-full bg-blue-600 blur-[120px]" />
        </div>
        <div className="absolute inset-0 opacity-[0.1]" style={{ backgroundImage: 'radial-gradient(#fff 1px, transparent 1px)', backgroundSize: '24px 24px' }} />

        <div className="relative z-10 max-w-md text-center">
        <motion.div
            initial={{ scale: 0.9, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            className="flex items-center justify-center gap-3 mb-6 "
        >
            <div className="w-12 h-12 bg-indigo-500 rounded-2xl flex items-center justify-center">
                <ShieldCheck className="text-white" size={28} />
            </div>

            <span className="text-2xl font-bold text-white text-slate-900 tracking-tight">
                NLQ Engine
            </span>
        </motion.div>
            
          <h2 className="text-3xl font-bold text-white mb-4">Start your journey today</h2>
          <p className="text-slate-400 leading-relaxed mb-8">Join over 10,000+ teams using ChatSaaS to automate their customer success workflows with AI.</p>
          
          <div className="grid grid-cols-2 gap-4 text-left">
            {[ '99.9% Uptime', 'Cloud Sync', 'Encryption', '24/7 Support'].map((feat) => (
              <div key={feat} className="flex items-center gap-2 text-xs font-semibold text-slate-300">
                <CheckCircle2 size={14} className="text-indigo-400" /> {feat}
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* --- RIGHT SIDE: Registration Form --- */}
      <div className="flex-1 flex flex-col items-center justify-center p-6 sm:p-12 bg-slate-50/50 overflow-y-auto">
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} className="w-full max-w-sm py-8">
          
          <div className="mb-8 text-center lg:text-left">
            <h1 className="text-2xl font-bold text-slate-900 mb-2">Create an account</h1>
          
          </div>

          <form onSubmit={(e) => { e.preventDefault(); register(); }} className="space-y-4">
            {/* Full Name */}
            <div>
              <label className="block text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1.5 px-1">Full Name</label>
              <div className="relative">
                <User size={16} className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" />
                <input type="text" placeholder="Sarah Connor" required
                  className="w-full bg-white border border-slate-200 rounded-xl py-3 pl-11 pr-4 focus:border-indigo-500 focus:ring-4 focus:ring-indigo-500/5 transition-all text-sm font-medium outline-none"
                  onChange={(e) => setFormData({...formData, name: e.target.value})} />
              </div>
            </div>

            {/* Username */}
             <div>
              <label className="block text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1.5 px-1">Username</label>
              <div className="relative">
                <User size={16} className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" />
                <input type="text" placeholder="E-mail or Username" required
                  className="w-full bg-white border border-slate-200 rounded-xl py-3 pl-11 pr-4 focus:border-indigo-500 focus:ring-4 focus:ring-indigo-500/5 transition-all text-sm font-medium outline-none"
                  onChange={(e) => setFormData({...formData, username: e.target.value})} />
              </div>
            </div>

            {/* Role Dropdown */}
            <div>
              <label className="block text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1.5 px-1">
                Role
              </label>
              <div className="relative">
                <User
                  size={16}
                  className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400 pointer-events-none"
                />
                <select
                  required
                  value={formData.role || ""}
                  onChange={(e) =>
                    setFormData({ ...formData, role: e.target.value })
                  }
                  className="w-full bg-white border border-slate-200 rounded-xl py-3 pl-11 pr-4 focus:border-indigo-500 focus:ring-4 focus:ring-indigo-500/5 transition-all text-sm font-medium outline-none appearance-none"
                >
                  <option value="" disabled>
                    Select role
                  </option>
                  <option value="staff">Staff</option>
                  <option value="manager">Manager</option>
                </select>
              </div>
            </div>

            {/* Email */}
            <div>
              <label className="block text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1.5 px-1">Email</label>
              <div className="relative">
                <Mail size={16} className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" />
                <input type="email" placeholder="sarah@skynet.com" required
                  className="w-full bg-white border border-slate-200 rounded-xl py-3 pl-11 pr-4 focus:border-indigo-500 focus:ring-4 focus:ring-indigo-500/5 transition-all text-sm font-medium outline-none"
                  onChange={(e) => setFormData({...formData, email: e.target.value})} />
              </div>
            </div>

            {/* Password */}
            <div>
              <label className="block text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1.5 px-1">Choose Password</label>
              <div className="relative group">
                <Lock size={16} className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400 group-focus-within:text-indigo-500 transition-colors" />
                <input 
                  type={showPassword ? 'text' : 'password'} 
                  placeholder="••••••••" 
                  className="w-full bg-white border border-slate-200 rounded-xl py-3 pl-11 pr-12 focus:border-indigo-500 focus:ring-4 focus:ring-indigo-500/5 transition-all text-sm font-medium outline-none"
                  onChange={(e) => setFormData({...formData, password: e.target.value})} />
                <button type="button" onClick={() => setShowPassword(!showPassword)} className="absolute right-4 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600 transition-colors">
                  {showPassword ? <EyeOff size={16} /> : <Eye size={16} />}
                </button>
              </div>
              
              {/* Strength Meter */}
              {formData.password && (
                <div className="mt-2 flex items-center gap-2">
                   <div className="flex-1 h-1 bg-slate-200 rounded-full overflow-hidden">
                      <motion.div initial={{ width: 0 }} animate={{ width: passwordStrength === 'Weak' ? '33%' : passwordStrength === 'Medium' ? '66%' : '100%' }} className={`h-full ${strengthColor}`} />
                   </div>
                   <span className="text-[10px] font-bold text-slate-500 uppercase">{passwordStrength}</span>
                </div>
              )}
            </div>

            <div className="flex items-start gap-2 pt-2 px-1">
              <input type="checkbox" id="terms" required className="mt-1 w-4 h-4 rounded-md accent-indigo-600 border-slate-300" />
              <label htmlFor="terms" className="text-xs text-slate-500 font-medium leading-relaxed">
                I agree to the <a href="#" className="text-indigo-600 font-bold underline underline-offset-4">Terms</a> and <a href="#" className="text-indigo-600 font-bold underline underline-offset-4">Privacy Policy</a>.
              </label>
            </div>

            <button type="submit" className="w-full bg-indigo-600 hover:bg-indigo-700 py-3.5 rounded-xl text-white font-bold text-sm shadow-xl shadow-indigo-100 transition-all active:scale-[0.98] flex items-center justify-center gap-2 group mt-4">
              Create My Account
              <ArrowRight size={18} className="group-hover:translate-x-1 transition-transform" />
            </button>
          </form>

          <p className="mt-8 text-center text-sm font-medium text-slate-500">
            Already a member? <a href="/" className="text-indigo-600 hover:underline"><b>Login</b></a>
          </p>
        </motion.div>
      </div>
    </div>
    </>
  );
}
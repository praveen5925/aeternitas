import { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { useDispatch, useSelector } from 'react-redux';
import { register, clearError } from '../store/slices/authSlice';

function Register() {
  const [form, setForm] = useState({ name: '', email: '', password: '', confirm: '' });
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const { user, loading, error } = useSelector((s) => s.auth);

  useEffect(() => { if (user) navigate('/'); }, [user, navigate]);
  useEffect(() => { dispatch(clearError()); }, [dispatch]);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (form.password !== form.confirm) return;
    dispatch(register({ name: form.name, email: form.email, password: form.password }));
  };

  return (
    <div className="pt-28 min-h-screen flex items-center justify-center pb-16">
      <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} className="w-full max-w-md">
        <div className="bg-white card p-8 md:p-12">
          <div className="text-center mb-8">
            <h1 className="font-serif text-3xl font-bold">Create Account</h1>
            <p className="text-luxury/60 mt-2">Join the Aeternitas family</p>
          </div>

          {error && <p className="text-red-500 text-sm bg-red-50 p-3 mb-4">{error}</p>}

          <form onSubmit={handleSubmit} className="space-y-5">
            {['name', 'email', 'password', 'confirm'].map((field) => (
              <div key={field}>
                <label className="text-sm font-medium block mb-2 capitalize">{field === 'confirm' ? 'Confirm Password' : field}</label>
                <input type={field.includes('password') || field === 'confirm' ? 'password' : field === 'email' ? 'email' : 'text'}
                  value={form[field]} onChange={(e) => setForm({ ...form, [field]: e.target.value })} required
                  className="w-full border border-gray-200 p-3 outline-none focus:border-gold transition-colors" />
              </div>
            ))}
            <button type="submit" disabled={loading}
              className="btn-primary w-full flex items-center justify-center gap-2">
              {loading ? <span className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin" /> : 'Create Account'}
            </button>
          </form>

          <div className="mt-6 text-center text-sm">
            <span className="text-luxury/60">Already have an account? </span>
            <Link to="/login" className="text-gold font-semibold hover:underline">Sign In</Link>
          </div>
        </div>
      </motion.div>
    </div>
  );
}

export default Register;

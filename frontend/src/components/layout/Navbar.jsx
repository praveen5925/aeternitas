import { useState } from 'react';
import { Link } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import { HiMenu, HiX, HiSearch, HiHeart, HiShoppingCart, HiUser, HiSun, HiMoon } from 'react-icons/hi';
import { useSelector, useDispatch } from 'react-redux';
import { logout } from '../../store/slices/authSlice';

function Navbar() {
  const [open, setOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [search, setSearch] = useState('');
  const [dark, setDark] = useState(false);
  const [dropdown, setDropdown] = useState(false);
  const dispatch = useDispatch();
  const { user } = useSelector((s) => s.auth);
  const { items } = useSelector((s) => s.cart);

  const toggleDark = () => {
    setDark(!dark);
    document.documentElement.classList.toggle('dark');
  };

  const menu = [
    { name: 'Home', path: '/' },
    { name: 'Collections', path: '/products' },
    { name: 'Necklaces', path: '/products?category=Necklaces' },
    { name: 'Diamond', path: '/products?category=Diamond Collection' },
    { name: 'Bridal', path: '/products?category=Bridal Sets' },
    { name: 'Earrings', path: '/products?category=Earrings' },
    { name: 'Rings', path: '/products?category=Rings' },
    { name: 'About', path: '/about' },
    { name: 'Contact', path: '/contact' },
  ];

  return (
    <nav className="fixed top-0 left-0 w-full z-50 bg-luxury/95 backdrop-blur-md border-b border-gold/20">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-20">
          <button className="lg:hidden text-gold text-2xl" onClick={() => setOpen(!open)}>
            {open ? <HiX /> : <HiMenu />}
          </button>

          <Link to="/" className="font-serif text-3xl md:text-4xl text-gold font-bold tracking-[6px]">
            AETERNITAS
          </Link>

          <div className="hidden lg:flex items-center gap-8">
            {menu.map((item) => (
              <Link key={item.name} to={item.path}
                className="text-cream/80 hover:text-gold text-sm uppercase tracking-[2px] transition-colors">
                {item.name}
              </Link>
            ))}
          </div>

          <div className="flex items-center gap-4">
            <button onClick={() => setSearchOpen(!searchOpen)} className="text-cream/80 hover:text-gold text-xl transition-colors">
              <HiSearch />
            </button>
            <button onClick={toggleDark} className="text-cream/80 hover:text-gold text-xl transition-colors">
              {dark ? <HiSun /> : <HiMoon />}
            </button>
            <Link to="/wishlist" className="text-cream/80 hover:text-gold text-xl transition-colors">
              <HiHeart />
            </Link>
            <Link to="/cart" className="text-cream/80 hover:text-gold text-xl transition-colors relative">
              <HiShoppingCart className="text-xl" />
              {items.length > 0 && (
                <span className="absolute -top-2 -right-2 bg-gold text-luxury text-xs font-bold rounded-full w-5 h-5 flex items-center justify-center">
                  {items.length}
                </span>
              )}
            </Link>
            {user ? (
              <div className="relative">
                <button onClick={() => setDropdown(!dropdown)} className="text-cream/80 hover:text-gold text-xl transition-colors">
                  <HiUser />
                </button>
                <AnimatePresence>
                  {dropdown && (
                    <motion.div initial={{ opacity: 0, y: -10 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -10 }}
                      className="absolute right-0 mt-3 w-48 bg-white shadow-2xl border border-gold/20">
                      <div className="p-4 border-b border-gray-100">
                        <p className="font-semibold text-sm">{user.name}</p>
                        <p className="text-xs text-gray-500">{user.email}</p>
                      </div>
                      <Link to="/profile" className="block px-4 py-3 text-sm hover:bg-gold/10">Profile</Link>
                      {user.isAdmin && (
                        <Link to="/admin" className="block px-4 py-3 text-sm hover:bg-gold/10">Admin</Link>
                      )}
                      <button onClick={() => dispatch(logout())} className="block w-full text-left px-4 py-3 text-sm text-red-500 hover:bg-red-50">
                        Logout
                      </button>
                    </motion.div>
                  )}
                </AnimatePresence>
              </div>
            ) : (
              <Link to="/login" className="text-cream/80 hover:text-gold text-sm uppercase tracking-[1px] transition-colors">
                Sign In
              </Link>
            )}
          </div>
        </div>
      </div>

      <AnimatePresence>
        {open && (
          <motion.div initial={{ height: 0 }} animate={{ height: 'auto' }} exit={{ height: 0 }}
            className="lg:hidden overflow-hidden bg-luxury border-t border-gold/20">
            <div className="px-4 py-4 space-y-3">
              {menu.map((item) => (
                <Link key={item.name} to={item.path} onClick={() => setOpen(false)}
                  className="block text-cream/80 hover:text-gold text-sm uppercase tracking-[2px]">
                  {item.name}
                </Link>
              ))}
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      <AnimatePresence>
        {searchOpen && (
          <motion.div initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}
            className="bg-luxury border-t border-gold/20 overflow-hidden">
            <div className="max-w-3xl mx-auto px-4 py-4">
              <div className="flex items-center bg-white/10 rounded-full px-6">
                <HiSearch className="text-gold text-xl" />
                <input type="text" value={search} onChange={(e) => setSearch(e.target.value)}
                  placeholder="Search for jewellery..."
                  className="w-full bg-transparent text-cream px-4 py-3 text-sm outline-none placeholder:text-cream/40" />
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </nav>
  );
}

export default Navbar;

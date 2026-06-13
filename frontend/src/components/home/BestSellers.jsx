import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';
import { HiStar, HiShoppingCart } from 'react-icons/hi';
import { useDispatch } from 'react-redux';
import { addToCart } from '../../store/slices/cartSlice';
import api from '../../utils/api';

function BestSellers() {
  const [products, setProducts] = useState([]);
  const dispatch = useDispatch();

  useEffect(() => {
    api.get('/products/bestsellers').then((res) => setProducts(res.data)).catch(() => {});
  }, []);

  if (!products.length) return null;

  return (
    <section className="py-20 bg-cream">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <p className="section-subtitle">Best Sellers</p>
        <h2 className="section-title">Most Loved Pieces</h2>
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-6">
          {products.map((p, i) => (
            <motion.div key={p._id} initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} transition={{ delay: i * 0.1 }}
              className="group bg-white overflow-hidden card">
              <Link to={`/products/${p._id}`} className="block relative overflow-hidden h-56">
                <img src={p.images?.[0] || '/images/img1.jpg'} alt={p.name}
                  className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110" />
                <div className="absolute inset-0 ring-1 ring-gold/0 group-hover:ring-gold/40 ring-2 transition-all duration-500 pointer-events-none" />
              </Link>
              <div className="p-4">
                <Link to={`/products/${p._id}`} className="font-semibold text-sm text-luxury hover:text-gold block truncate">{p.name}</Link>
                <div className="flex items-center gap-1 mt-1">
                  {[...Array(5)].map((_, i) => (
                    <HiStar key={i} className={`text-xs ${i < Math.round(p.rating) ? 'text-gold' : 'text-gray-300'}`} />
                  ))}
                </div>
                <div className="flex items-center justify-between mt-3">
                  <span className="text-lg font-bold text-luxury">₹{p.price.toLocaleString('en-IN')}</span>
                  <button onClick={() => dispatch(addToCart({ product: p._id, name: p.name, image: p.images?.[0] || '', price: p.price, qty: 1 }))}
                    className="w-9 h-9 rounded-full bg-gold/10 text-gold flex items-center justify-center hover:bg-gold hover:text-white transition-all">
                    <HiShoppingCart />
                  </button>
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default BestSellers;

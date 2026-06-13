import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';
import { HiHeart, HiShoppingCart, HiStar } from 'react-icons/hi';
import { useDispatch, useSelector } from 'react-redux';
import { addToCart } from '../../store/slices/cartSlice';
import api from '../../utils/api';

function Featured() {
  const [products, setProducts] = useState([]);
  const dispatch = useDispatch();
  const { user } = useSelector((s) => s.auth);

  useEffect(() => {
    api.get('/products/featured').then((res) => setProducts(res.data)).catch(() => {});
  }, []);

  if (!products.length) return null;

  return (
    <section className="py-20 bg-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <p className="section-subtitle">Featured</p>
        <h2 className="section-title">Featured Collections</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          {products.map((p, i) => (
            <motion.div key={p._id} initial={{ opacity: 0, y: 30 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} transition={{ delay: i * 0.1 }}
              className="group card">
              <Link to={`/products/${p._id}`} className="block relative overflow-hidden h-72">
                <img src={p.images?.[0] || '/images/img1.jpg'} alt={p.name}
                  className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110" />
                <div className="absolute inset-0 bg-gradient-to-t from-luxury/60 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500" />
                <button className="absolute top-4 right-4 w-10 h-10 rounded-full bg-white/80 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-all duration-300 hover:bg-gold hover:text-white">
                  <HiHeart />
                </button>
                {p.originalPrice && (
                  <span className="absolute top-4 left-4 bg-maroon text-cream text-xs font-semibold px-3 py-1">
                    {Math.round((1 - p.price / p.originalPrice) * 100)}% OFF
                  </span>
                )}
              </Link>
              <div className="p-5">
                <p className="text-xs text-gold font-medium uppercase tracking-[2px] mb-1">{p.metal}</p>
                <Link to={`/products/${p._id}`} className="font-semibold text-luxury hover:text-gold transition-colors">{p.name}</Link>
                <div className="flex items-center gap-1 mt-2">
                  {[...Array(5)].map((_, i) => (
                    <HiStar key={i} className={`text-sm ${i < Math.round(p.rating) ? 'text-gold' : 'text-gray-300'}`} />
                  ))}
                  <span className="text-xs text-gray-500 ml-1">({p.numReviews})</span>
                </div>
                <div className="flex items-center justify-between mt-4">
                  <div>
                    <span className="text-xl font-bold text-luxury">₹{p.price.toLocaleString('en-IN')}</span>
                    {p.originalPrice && <span className="text-sm text-gray-400 line-through ml-2">₹{p.originalPrice.toLocaleString('en-IN')}</span>}
                  </div>
                </div>
                <button onClick={() => dispatch(addToCart({ product: p._id, name: p.name, image: p.images?.[0] || '', price: p.price, qty: 1 }))}
                  className="w-full mt-4 btn-primary text-center flex items-center justify-center gap-2">
                  <HiShoppingCart /> Add to Cart
                </button>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default Featured;

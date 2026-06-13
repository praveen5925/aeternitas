import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { HiHeart, HiShoppingCart, HiTrash } from 'react-icons/hi';
import { useDispatch } from 'react-redux';
import { addToCart } from '../store/slices/cartSlice';
import api from '../utils/api';

function Wishlist() {
  const [products, setProducts] = useState([]);
  const dispatch = useDispatch();

  useEffect(() => {
    api.get('/wishlist').then((res) => setProducts(res.data.products)).catch(() => {});
  }, []);

  const remove = async (id) => {
    await api.post('/wishlist', { productId: id });
    setProducts(products.filter((p) => p._id !== id));
  };

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="pt-28 pb-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="font-serif text-4xl font-bold mb-10">My Wishlist</h1>
        {products.length === 0 ? (
          <div className="text-center py-20">
            <HiHeart className="text-6xl text-gray-300 mx-auto mb-6" />
            <p className="text-xl text-luxury/60 mb-6">Your wishlist is empty</p>
            <Link to="/products" className="btn-primary inline-block">Explore Products</Link>
          </div>
        ) : (
          <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
            {products.map((p) => (
              <motion.div key={p._id} layout className="group bg-white card overflow-hidden">
                <Link to={`/products/${p._id}`} className="block relative overflow-hidden h-56">
                  <img src={p.images?.[0] || '/images/img1.jpg'} alt={p.name}
                    className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110" />
                  <button onClick={() => remove(p._id)}
                    className="absolute top-3 right-3 w-9 h-9 rounded-full bg-white/80 flex items-center justify-center hover:bg-red-500 hover:text-white transition-all">
                    <HiTrash />
                  </button>
                </Link>
                <div className="p-4">
                  <Link to={`/products/${p._id}`} className="font-semibold text-sm block truncate hover:text-gold">{p.name}</Link>
                  <p className="text-lg font-bold mt-2">₹{p.price.toLocaleString('en-IN')}</p>
                  <button onClick={() => dispatch(addToCart({ product: p._id, name: p.name, image: p.images?.[0] || '', price: p.price, qty: 1 }))}
                    className="w-full mt-3 btn-primary text-center text-xs py-2 flex items-center justify-center gap-2">
                    <HiShoppingCart /> Add to Cart
                  </button>
                </div>
              </motion.div>
            ))}
          </div>
        )}
      </div>
    </motion.div>
  );
}

export default Wishlist;

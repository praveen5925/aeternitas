import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Link, useSearchParams } from 'react-router-dom';
import { HiStar, HiShoppingCart, HiAdjustments, HiX } from 'react-icons/hi';
import { useDispatch } from 'react-redux';
import { addToCart } from '../store/slices/cartSlice';
import api from '../utils/api';

function Products() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filters, setFilters] = useState({ metal: '', price: '', sort: '' });
  const [showFilters, setShowFilters] = useState(false);
  const [searchParams] = useSearchParams();
  const dispatch = useDispatch();

  useEffect(() => {
    setLoading(true);
    const params = {};
    const keyword = searchParams.get('keyword');
    const category = searchParams.get('category');
    if (keyword) params.keyword = keyword;
    if (category) params.category = category;
    if (filters.sort) params.sort = filters.sort;
    api.get('/products', { params }).then((res) => {
      setProducts(res.data.products);
      setLoading(false);
    }).catch(() => setLoading(false));
  }, [searchParams, filters.sort]);

  const metals = ['Gold', 'Rose Gold', 'White Gold', 'Platinum', 'Silver'];
  const prices = [
    { label: 'Under ₹25,000', value: '0-25000' },
    { label: '₹25K - ₹50K', value: '25000-50000' },
    { label: '₹50K - ₹1L', value: '50000-100000' },
    { label: 'Above ₹1L', value: '100000-9999999' },
  ];

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="pt-28 pb-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between mb-10">
          <div>
            <h1 className="font-serif text-4xl font-bold text-luxury">
              {searchParams.get('category') || 'All Collections'}
            </h1>
            <p className="text-luxury/60 mt-1">{products.length} products found</p>
          </div>
          <button onClick={() => setShowFilters(!showFilters)}
            className="flex items-center gap-2 btn-outline py-2 px-4 text-xs">
            <HiAdjustments /> Filters
          </button>
        </div>

        <div className="flex gap-8">
          {showFilters && (
            <motion.div initial={{ width: 0, opacity: 0 }} animate={{ width: 260, opacity: 1 }}
              className="hidden md:block w-64 flex-shrink-0">
              <div className="bg-white p-6 card space-y-8 sticky top-28">
                <div>
                  <div className="flex items-center justify-between mb-4">
                    <h3 className="font-semibold">Metal</h3>
                    <button onClick={() => setFilters({ ...filters, metal: '' })}><HiX className="text-gray-400" /></button>
                  </div>
                  <div className="space-y-2">
                    {metals.map((m) => (
                      <label key={m} className="flex items-center gap-3 cursor-pointer">
                        <input type="radio" name="metal" checked={filters.metal === m} onChange={() => setFilters({ ...filters, metal: m })}
                          className="accent-gold" />
                        <span className="text-sm">{m}</span>
                      </label>
                    ))}
                  </div>
                </div>
                <div>
                  <h3 className="font-semibold mb-4">Price Range</h3>
                  <div className="space-y-2">
                    {prices.map((p) => (
                      <label key={p.value} className="flex items-center gap-3 cursor-pointer">
                        <input type="radio" name="price" checked={filters.price === p.value} onChange={() => setFilters({ ...filters, price: p.value })}
                          className="accent-gold" />
                        <span className="text-sm">{p.label}</span>
                      </label>
                    ))}
                  </div>
                </div>
                <div>
                  <h3 className="font-semibold mb-4">Sort By</h3>
                  <select value={filters.sort} onChange={(e) => setFilters({ ...filters, sort: e.target.value })}
                    className="w-full border border-gray-200 p-3 text-sm outline-none focus:border-gold">
                    <option value="">Default</option>
                    <option value="price_asc">Price: Low to High</option>
                    <option value="price_desc">Price: High to Low</option>
                    <option value="rating">Rating</option>
                    <option value="newest">Newest</option>
                  </select>
                </div>
              </div>
            </motion.div>
          )}

          <div className="flex-1">
            {loading ? (
              <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
                {[...Array(8)].map((_, i) => (
                  <div key={i} className="bg-gray-100 animate-pulse h-80" />
                ))}
              </div>
            ) : products.length === 0 ? (
              <div className="text-center py-20">
                <p className="text-xl text-luxury/60">No products found</p>
              </div>
            ) : (
              <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
                {products.map((p, i) => (
                  <motion.div key={p._id} initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.05 }}
                    className="group bg-white card overflow-hidden">
                    <Link to={`/products/${p._id}`} className="block relative overflow-hidden h-56">
                      <img src={p.images?.[0] || '/images/img1.jpg'} alt={p.name}
                        className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110" />
                      {p.originalPrice && (
                        <span className="absolute top-3 left-3 bg-maroon text-cream text-xs font-semibold px-2 py-1">
                          -{Math.round((1 - p.price / p.originalPrice) * 100)}%
                        </span>
                      )}
                    </Link>
                    <div className="p-4">
                      <p className="text-xs text-gold uppercase tracking-wider mb-1">{p.metal}</p>
                      <Link to={`/products/${p._id}`} className="font-medium text-sm block truncate hover:text-gold">{p.name}</Link>
                      <div className="flex items-center gap-1 mt-1">
                        {[...Array(5)].map((_, i) => (
                          <HiStar key={i} className={`text-xs ${i < Math.round(p.rating) ? 'text-gold' : 'text-gray-300'}`} />
                        ))}
                        <span className="text-xs text-gray-400 ml-1">({p.numReviews})</span>
                      </div>
                      <div className="flex items-center justify-between mt-3">
                        <span className="text-lg font-bold">₹{p.price.toLocaleString('en-IN')}</span>
                        <button onClick={() => dispatch(addToCart({ product: p._id, name: p.name, image: p.images?.[0] || '', price: p.price, qty: 1 }))}
                          className="w-9 h-9 rounded-full bg-gold/10 text-gold flex items-center justify-center hover:bg-gold hover:text-white transition-all">
                          <HiShoppingCart />
                        </button>
                      </div>
                    </div>
                  </motion.div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </motion.div>
  );
}

export default Products;

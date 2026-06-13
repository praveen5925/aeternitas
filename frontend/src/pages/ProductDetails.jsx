import { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { HiStar, HiShoppingCart, HiHeart, HiMinus, HiPlus, HiShieldCheck } from 'react-icons/hi';
import { useDispatch } from 'react-redux';
import { addToCart } from '../store/slices/cartSlice';
import api from '../utils/api';

function ProductDetails() {
  const { id } = useParams();
  const [product, setProduct] = useState(null);
  const [qty, setQty] = useState(1);
  const [activeImg, setActiveImg] = useState(0);
  const dispatch = useDispatch();

  useEffect(() => {
    api.get(`/products/${id}`).then((res) => setProduct(res.data)).catch(() => {});
  }, [id]);

  if (!product) {
    return (
      <div className="pt-28 flex items-center justify-center min-h-screen">
        <div className="w-16 h-16 border-4 border-gold border-t-transparent rounded-full animate-spin" />
      </div>
    );
  }

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="pt-28 pb-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-sm text-luxury/50 mb-8 flex items-center gap-2">
          <Link to="/" className="hover:text-gold">Home</Link>
          <span>/</span>
          <Link to="/products" className="hover:text-gold">Products</Link>
          <span>/</span>
          <span className="text-luxury">{product.name}</span>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
          <div>
            <div className="relative overflow-hidden h-96 md:h-[500px] bg-gray-50 mb-4 group cursor-crosshair">
              <img src={product.images?.[activeImg] || '/images/img1.jpg'} alt={product.name}
                className="w-full h-full object-contain transition-transform duration-700 group-hover:scale-150" />
              {product.originalPrice && (
                <span className="absolute top-4 left-4 bg-maroon text-cream text-sm font-semibold px-4 py-1">
                  {Math.round((1 - product.price / product.originalPrice) * 100)}% OFF
                </span>
              )}
            </div>
            {product.images?.length > 1 && (
              <div className="flex gap-3">
                {product.images.map((img, i) => (
                  <button key={i} onClick={() => setActiveImg(i)}
                    className={`w-20 h-20 border-2 overflow-hidden transition-all ${i === activeImg ? 'border-gold' : 'border-gray-200'}`}>
                    <img src={img} alt="" className="w-full h-full object-cover" />
                  </button>
                ))}
              </div>
            )}
          </div>

          <div>
            <p className="text-gold uppercase tracking-[3px] text-sm font-medium mb-2">{product.metal}</p>
            <h1 className="font-serif text-3xl md:text-4xl font-bold text-luxury mb-4">{product.name}</h1>

            <div className="flex items-center gap-3 mb-6">
              <div className="flex items-center gap-1">
                {[...Array(5)].map((_, i) => (
                  <HiStar key={i} className={`${i < Math.round(product.rating) ? 'text-gold' : 'text-gray-300'} text-lg`} />
                ))}
              </div>
              <span className="text-sm text-luxury/60">{product.rating} ({product.numReviews} reviews)</span>
            </div>

            <div className="mb-8">
              <span className="text-4xl font-bold text-luxury">₹{product.price.toLocaleString('en-IN')}</span>
              {product.originalPrice && (
                <span className="text-xl text-gray-400 line-through ml-4">₹{product.originalPrice.toLocaleString('en-IN')}</span>
              )}
              <p className="text-sm text-green-600 font-medium mt-1">Inclusive of all taxes</p>
            </div>

            <div className="border-t border-b border-gray-200 py-6 space-y-4 mb-8">
              <div className="flex justify-between text-sm">
                <span className="text-luxury/60">Purity</span>
                <span className="font-medium">{product.purity || '22K'}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-luxury/60">Weight</span>
                <span className="font-medium">{product.weight || 'N/A'}</span>
              </div>
              {product.diamondCarat && (
                <div className="flex justify-between text-sm">
                  <span className="text-luxury/60">Diamond Carat</span>
                  <span className="font-medium">{product.diamondCarat}</span>
                </div>
              )}
              <div className="flex justify-between text-sm">
                <span className="text-luxury/60">Stock</span>
                <span className={`font-medium ${product.stock > 0 ? 'text-green-600' : 'text-red-500'}`}>
                  {product.stock > 0 ? 'In Stock' : 'Out of Stock'}
                </span>
              </div>
            </div>

            <p className="text-luxury/70 leading-relaxed mb-8">{product.description}</p>

            <div className="flex items-center gap-4 mb-8">
              <div className="flex items-center border border-gray-300">
                <button onClick={() => qty > 1 && setQty(qty - 1)} className="px-4 py-3 hover:bg-gray-50"><HiMinus /></button>
                <span className="px-6 py-3 font-medium border-x border-gray-300">{qty}</span>
                <button onClick={() => setQty(qty + 1)} className="px-4 py-3 hover:bg-gray-50"><HiPlus /></button>
              </div>
            </div>

            <div className="flex gap-4 flex-wrap">
              <button onClick={() => dispatch(addToCart({ product: product._id, name: product.name, image: product.images?.[0] || '', price: product.price, qty }))}
                className="btn-primary flex items-center gap-2"><HiShoppingCart /> Add to Cart</button>
              <button className="btn-outline">Buy Now</button>
              <button className="w-14 h-14 border-2 border-gray-300 flex items-center justify-center hover:border-gold hover:text-gold transition-all">
                <HiHeart className="text-xl" />
              </button>
            </div>

            <div className="mt-8 p-6 bg-gold/5 border border-gold/20">
              <div className="flex items-start gap-4">
                <HiShieldCheck className="text-gold text-2xl mt-1" />
                <div>
                  <p className="font-semibold text-sm">100% Certified & Authentic</p>
                  <p className="text-sm text-luxury/60 mt-1">This product comes with certificate of authenticity and BIS hallmark.</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </motion.div>
  );
}

export default ProductDetails;

import { useSelector, useDispatch } from 'react-redux';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { HiTrash, HiMinus, HiPlus, HiShoppingCart, HiArrowLeft } from 'react-icons/hi';
import { removeFromCart, updateQty } from '../store/slices/cartSlice';

function Cart() {
  const { items } = useSelector((s) => s.cart);
  const dispatch = useDispatch();

  const subtotal = items.reduce((acc, item) => acc + item.price * item.qty, 0);
  const gst = subtotal * 0.03;
  const total = subtotal + gst;

  if (items.length === 0) {
    return (
      <div className="pt-28 min-h-screen flex items-center justify-center">
        <div className="text-center">
          <HiShoppingCart className="text-6xl text-gray-300 mx-auto mb-6" />
          <h2 className="text-2xl font-semibold mb-2">Your cart is empty</h2>
          <p className="text-luxury/60 mb-8">Looks like you haven't added anything yet.</p>
          <Link to="/products" className="btn-primary inline-block">Continue Shopping</Link>
        </div>
      </div>
    );
  }

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="pt-28 pb-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="font-serif text-4xl font-bold mb-10">Shopping Cart</h1>
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-10">
          <div className="lg:col-span-2 space-y-4">
            {items.map((item) => (
              <motion.div key={item.product} layout className="bg-white card p-6 flex gap-6">
                <div className="w-24 h-24 md:w-32 md:h-32 overflow-hidden flex-shrink-0">
                  <img src={item.image || '/images/img1.jpg'} alt={item.name} className="w-full h-full object-cover" />
                </div>
                <div className="flex-1">
                  <Link to={`/products/${item.product}`} className="font-semibold text-lg hover:text-gold">{item.name}</Link>
                  <p className="text-xl font-bold mt-2">₹{item.price.toLocaleString('en-IN')}</p>
                  <div className="flex items-center justify-between mt-4">
                    <div className="flex items-center border border-gray-300">
                      <button onClick={() => item.qty > 1 && dispatch(updateQty({ id: item.product, qty: item.qty - 1 }))}
                        className="px-3 py-2 hover:bg-gray-50"><HiMinus /></button>
                      <span className="px-4 py-2 font-medium border-x border-gray-300">{item.qty}</span>
                      <button onClick={() => dispatch(updateQty({ id: item.product, qty: item.qty + 1 }))}
                        className="px-3 py-2 hover:bg-gray-50"><HiPlus /></button>
                    </div>
                    <button onClick={() => dispatch(removeFromCart(item.product))}
                      className="text-red-400 hover:text-red-600 transition-colors">
                      <HiTrash className="text-xl" />
                    </button>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>

          <div className="bg-white card p-8 h-fit sticky top-28">
            <h3 className="font-serif text-2xl font-bold mb-6">Order Summary</h3>
            <div className="space-y-4 text-sm">
              <div className="flex justify-between">
                <span className="text-luxury/60">Subtotal</span>
                <span className="font-medium">₹{subtotal.toLocaleString('en-IN')}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-luxury/60">GST (3%)</span>
                <span className="font-medium">₹{gst.toLocaleString('en-IN')}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-luxury/60">Shipping</span>
                <span className="text-green-600 font-medium">Free</span>
              </div>
              <div className="border-t pt-4 mt-4">
                <div className="flex justify-between text-lg font-bold">
                  <span>Total</span>
                  <span>₹{total.toLocaleString('en-IN')}</span>
                </div>
              </div>
            </div>
            <Link to="/checkout" className="btn-primary w-full text-center block mt-6">Proceed to Checkout</Link>
            <Link to="/products" className="flex items-center justify-center gap-2 mt-4 text-sm text-luxury/60 hover:text-gold transition-colors">
              <HiArrowLeft /> Continue Shopping
            </Link>
          </div>
        </div>
      </div>
    </motion.div>
  );
}

export default Cart;

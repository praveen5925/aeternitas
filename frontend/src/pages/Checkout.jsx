import { useState } from 'react';
import { useSelector, useDispatch } from 'react-redux';
import { useNavigate } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import { HiCheck, HiLockClosed } from 'react-icons/hi';
import { clearCart } from '../store/slices/cartSlice';
import api from '../utils/api';

function Checkout() {
  const [step, setStep] = useState(1);
  const [address, setAddress] = useState({ street: '', city: '', state: '', zip: '', country: 'India' });
  const [payment, setPayment] = useState('razorpay');
  const navigate = useNavigate();
  const dispatch = useDispatch();
  const { items } = useSelector((s) => s.cart);
  const { user } = useSelector((s) => s.auth);

  const subtotal = items.reduce((acc, i) => acc + i.price * i.qty, 0);
  const gst = subtotal * 0.03;
  const total = subtotal + gst;

  if (!user) { navigate('/login'); return null; }
  if (items.length === 0) { navigate('/cart'); return null; }

  const placeOrder = async () => {
    try {
      const orderData = {
        orderItems: items.map((i) => ({ product: i.product, name: i.name, image: i.image, price: i.price, qty: i.qty })),
        shippingAddress: address,
        paymentMethod: payment,
        itemsPrice: subtotal,
        taxPrice: gst,
        shippingPrice: 0,
        totalPrice: total,
      };
      const { data } = await api.post('/orders', orderData);
      if (payment === 'razorpay') {
        const { data: razorpayOrder } = await api.post('/orders/razorpay', { amount: total });
        const options = {
          key: await api.get('/config/razorpay').then(r => r.data),
          amount: razorpayOrder.amount,
          currency: 'INR',
          name: 'AETERNITAS',
          description: `Order #${data._id}`,
          order_id: razorpayOrder.id,
          handler: () => {
            dispatch(clearCart());
            navigate('/');
          },
        };
        const rzp = new window.Razorpay(options);
        rzp.open();
      } else {
        dispatch(clearCart());
        navigate('/');
      }
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="pt-28 pb-16">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="font-serif text-4xl font-bold mb-10">Checkout</h1>

        <div className="flex items-center justify-center gap-0 mb-12">
          {['Shipping', 'Payment', 'Review'].map((s, i) => (
            <div key={s} className="flex items-center">
              <div className={`w-10 h-10 rounded-full flex items-center justify-center text-sm font-semibold transition-all
                ${step > i + 1 ? 'bg-green-500 text-white' : step === i + 1 ? 'bg-gold text-luxury' : 'bg-gray-200 text-gray-500'}`}>
                {step > i + 1 ? <HiCheck /> : i + 1}
              </div>
              <span className={`ml-2 text-sm font-medium ${step === i + 1 ? 'text-gold' : 'text-gray-400'}`}>{s}</span>
              {i < 2 && <div className={`w-16 md:w-24 h-0.5 mx-4 ${step > i + 1 ? 'bg-green-500' : 'bg-gray-200'}`} />}
            </div>
          ))}
        </div>

        <AnimatePresence mode="wait">
          {step === 1 && (
            <motion.div key="shipping" initial={{ opacity: 0, x: 50 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: -50 }}>
              <div className="bg-white card p-8">
                <h2 className="font-serif text-2xl font-bold mb-6">Shipping Address</h2>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  {['street', 'city', 'state', 'zip'].map((field) => (
                    <div key={field} className={field === 'street' ? 'md:col-span-2' : ''}>
                      <label className="text-sm font-medium text-luxury/70 block mb-2 capitalize">{field}</label>
                      <input type="text" value={address[field]} onChange={(e) => setAddress({ ...address, [field]: e.target.value })}
                        className="w-full border border-gray-200 p-3 outline-none focus:border-gold transition-colors"
                        placeholder={`Enter your ${field}`} />
                    </div>
                  ))}
                </div>
                <button onClick={() => setStep(2)} className="btn-primary mt-8">Continue to Payment</button>
              </div>
            </motion.div>
          )}

          {step === 2 && (
            <motion.div key="payment" initial={{ opacity: 0, x: 50 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: -50 }}>
              <div className="bg-white card p-8">
                <h2 className="font-serif text-2xl font-bold mb-6">Payment Method</h2>
                <div className="space-y-4">
                  {[
                    { id: 'razorpay', label: 'Razorpay', desc: 'Pay via UPI, Cards, Net Banking' },
                    { id: 'cod', label: 'Cash on Delivery', desc: 'Pay when you receive' },
                  ].map((m) => (
                    <label key={m.id} className={`flex items-center gap-4 p-5 border-2 cursor-pointer transition-all ${payment === m.id ? 'border-gold bg-gold/5' : 'border-gray-200'}`}>
                      <input type="radio" name="payment" value={m.id} checked={payment === m.id} onChange={(e) => setPayment(e.target.value)} className="accent-gold" />
                      <div>
                        <p className="font-semibold">{m.label}</p>
                        <p className="text-sm text-luxury/60">{m.desc}</p>
                      </div>
                    </label>
                  ))}
                </div>
                <div className="flex gap-4 mt-8">
                  <button onClick={() => setStep(1)} className="btn-outline">Back</button>
                  <button onClick={() => setStep(3)} className="btn-primary">Review Order</button>
                </div>
              </div>
            </motion.div>
          )}

          {step === 3 && (
            <motion.div key="review" initial={{ opacity: 0, x: 50 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: -50 }}>
              <div className="bg-white card p-8">
                <h2 className="font-serif text-2xl font-bold mb-6">Review Order</h2>
                <div className="space-y-4 mb-8">
                  {items.map((item) => (
                    <div key={item.product} className="flex items-center gap-4 p-4 bg-gray-50">
                      <img src={item.image || '/images/img1.jpg'} alt={item.name} className="w-16 h-16 object-cover" />
                      <div className="flex-1">
                        <p className="font-medium">{item.name}</p>
                        <p className="text-sm text-luxury/60">Qty: {item.qty}</p>
                      </div>
                      <p className="font-bold">₹{(item.price * item.qty).toLocaleString('en-IN')}</p>
                    </div>
                  ))}
                </div>

                <div className="bg-gray-50 p-6 space-y-3 mb-8">
                  <h3 className="font-semibold mb-2">Shipping To</h3>
                  <p className="text-sm">{address.street}, {address.city}, {address.state} - {address.zip}</p>
                  <p className="text-sm font-medium text-gold">Payment: {payment === 'razorpay' ? 'Razorpay' : 'Cash on Delivery'}</p>
                </div>

                <div className="border-t pt-6 space-y-3">
                  <div className="flex justify-between text-sm"><span>Subtotal</span><span>₹{subtotal.toLocaleString('en-IN')}</span></div>
                  <div className="flex justify-between text-sm"><span>GST (3%)</span><span>₹{gst.toLocaleString('en-IN')}</span></div>
                  <div className="flex justify-between text-sm"><span>Shipping</span><span className="text-green-600">Free</span></div>
                  <div className="flex justify-between text-lg font-bold border-t pt-3"><span>Total</span><span>₹{total.toLocaleString('en-IN')}</span></div>
                </div>

                <div className="flex gap-4 mt-8">
                  <button onClick={() => setStep(2)} className="btn-outline">Back</button>
                  <button onClick={placeOrder} className="btn-primary flex items-center gap-2">
                    <HiLockClosed /> Place Order - ₹{total.toLocaleString('en-IN')}
                  </button>
                </div>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </motion.div>
  );
}

export default Checkout;

import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import api from '../utils/api';

function AdminOrders() {
  const [orders, setOrders] = useState([]);

  useEffect(() => {
    api.get('/orders').then((res) => setOrders(res.data)).catch(() => {});
  }, []);

  const markDelivered = async (id) => {
    await api.put(`/orders/${id}/deliver`);
    setOrders(orders.map((o) => o._id === id ? { ...o, isDelivered: true, status: 'Delivered' } : o));
  };

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="pt-28 pb-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="font-serif text-4xl font-bold mb-10">Orders</h1>
        <div className="bg-white card overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="bg-gray-50">
                <tr>
                  <th className="text-left p-4 font-semibold">Order ID</th>
                  <th className="text-left p-4 font-semibold">Customer</th>
                  <th className="text-left p-4 font-semibold">Total</th>
                  <th className="text-left p-4 font-semibold">Paid</th>
                  <th className="text-left p-4 font-semibold">Status</th>
                  <th className="text-left p-4 font-semibold">Date</th>
                  <th className="text-left p-4 font-semibold">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-100">
                {orders.map((o) => (
                  <tr key={o._id} className="hover:bg-gray-50">
                    <td className="p-4 font-mono text-xs">{o._id.slice(-8)}</td>
                    <td className="p-4">{o.user?.name || 'N/A'}</td>
                    <td className="p-4 font-medium">₹{o.totalPrice?.toLocaleString('en-IN')}</td>
                    <td className="p-4">
                      <span className={`px-2 py-1 text-xs font-semibold ${o.isPaid ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'}`}>
                        {o.isPaid ? 'Paid' : 'Unpaid'}
                      </span>
                    </td>
                    <td className="p-4">
                      <span className={`px-2 py-1 text-xs font-semibold ${o.status === 'Delivered' ? 'bg-green-100 text-green-700' : 'bg-yellow-100 text-yellow-700'}`}>
                        {o.status}
                      </span>
                    </td>
                    <td className="p-4 text-luxury/60">{new Date(o.createdAt).toLocaleDateString()}</td>
                    <td className="p-4">
                      {!o.isDelivered && (
                        <button onClick={() => markDelivered(o._id)}
                          className="text-xs bg-gold text-luxury px-3 py-1.5 font-semibold hover:bg-gold-dark transition-colors">
                          Mark Delivered
                        </button>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </motion.div>
  );
}

export default AdminOrders;

import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { HiChartBar, HiCube, HiShoppingCart, HiUsers, HiCurrencyRupee } from 'react-icons/hi';
import api from '../utils/api';

function AdminDashboard() {
  const [stats, setStats] = useState({ products: 0, orders: 0, users: 0, revenue: 0 });

  useEffect(() => {
    Promise.all([
      api.get('/products').then(r => r.data),
      api.get('/orders').then(r => r.data),
      api.get('/users').then(r => r.data),
    ]).then(([p, o, u]) => {
      const revenue = o.reduce((acc, order) => acc + (order.totalPrice || 0), 0);
      setStats({
        products: p.count || p.products?.length || 0,
        orders: o.length,
        users: u.length,
        revenue,
      });
    }).catch(() => {});
  }, []);

  const cards = [
    { label: 'Total Products', value: stats.products, icon: HiCube, color: 'bg-blue-500', link: '/admin/products' },
    { label: 'Total Orders', value: stats.orders, icon: HiShoppingCart, color: 'bg-green-500', link: '/admin/orders' },
    { label: 'Total Users', value: stats.users, icon: HiUsers, color: 'bg-purple-500', link: '/admin/users' },
    { label: 'Revenue', value: `₹${stats.revenue.toLocaleString('en-IN')}`, icon: HiCurrencyRupee, color: 'bg-gold-dark', link: '#' },
  ];

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="pt-28 pb-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between mb-10">
          <h1 className="font-serif text-4xl font-bold">Admin Dashboard</h1>
          <HiChartBar className="text-3xl text-gold" />
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
          {cards.map((c) => (
            <Link key={c.label} to={c.link} className="bg-white card p-6 flex items-center gap-4 group">
              <div className={`w-14 h-14 rounded-lg ${c.color} flex items-center justify-center`}>
                <c.icon className="text-white text-2xl" />
              </div>
              <div>
                <p className="text-sm text-luxury/60">{c.label}</p>
                <p className="text-2xl font-bold mt-1">{c.value}</p>
              </div>
            </Link>
          ))}
        </div>

        <div className="bg-white card p-8">
          <h2 className="font-serif text-2xl font-bold mb-6">Quick Actions</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {[
              { label: 'Manage Products', path: '/admin/products', desc: 'Add, edit or remove products' },
              { label: 'View Orders', path: '/admin/orders', desc: 'Process and track orders' },
              { label: 'Users', path: '/admin/users', desc: 'Manage registered users' },
            ].map((a) => (
              <Link key={a.label} to={a.path}
                className="border border-gray-200 p-6 hover:border-gold hover:bg-gold/5 transition-all text-center">
                <p className="font-semibold text-lg">{a.label}</p>
                <p className="text-sm text-luxury/60 mt-2">{a.desc}</p>
              </Link>
            ))}
          </div>
        </div>
      </div>
    </motion.div>
  );
}

export default AdminDashboard;

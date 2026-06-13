import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { HiPlus, HiPencil, HiTrash } from 'react-icons/hi';
import api from '../utils/api';

function AdminProducts() {
  const [products, setProducts] = useState([]);
  const [categories, setCategories] = useState([]);
  const [showForm, setShowForm] = useState(false);
  const [edit, setEdit] = useState(null);
  const [form, setForm] = useState({ name: '', description: '', price: '', metal: 'Gold', category: '', stock: 1 });

  useEffect(() => {
    api.get('/products').then((res) => setProducts(res.data.products || res.data)).catch(() => {});
    api.get('/categories').then((res) => setCategories(res.data.categories || res.data)).catch(() => {});
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (edit) {
        await api.put(`/products/${edit._id}`, form);
      } else {
        await api.post('/products', form);
      }
      setShowForm(false);
      setEdit(null);
      setForm({ name: '', description: '', price: '', metal: 'Gold', category: '', stock: 1 });
      const res = await api.get('/products');
      setProducts(res.data.products || res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('Delete this product?')) {
      await api.delete(`/products/${id}`);
      setProducts(products.filter((p) => p._id !== id));
    }
  };

  const openEdit = (p) => {
    setEdit(p);
    setForm({ name: p.name, description: p.description, price: p.price, metal: p.metal, category: p.category, stock: p.stock });
    setShowForm(true);
  };

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="pt-28 pb-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between mb-10">
          <h1 className="font-serif text-4xl font-bold">Products</h1>
          <button onClick={() => { setEdit(null); setForm({ name: '', description: '', price: '', metal: 'Gold', category: '', stock: 1 }); setShowForm(true); }}
            className="btn-primary flex items-center gap-2"><HiPlus /> Add Product</button>
        </div>

        {showForm && (
          <motion.div initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }} className="bg-white card p-8 mb-8">
            <h2 className="font-serif text-2xl font-bold mb-6">{edit ? 'Edit Product' : 'Add Product'}</h2>
            <form onSubmit={handleSubmit} className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {['name', 'description', 'price', 'stock'].map((field) => (
                <div key={field} className={field === 'description' ? 'md:col-span-2' : ''}>
                  <label className="text-sm font-medium block mb-2 capitalize">{field}</label>
                  {field === 'description' ? (
                    <textarea value={form[field]} onChange={(e) => setForm({ ...form, [field]: e.target.value })}
                      className="w-full border border-gray-200 p-3 outline-none focus:border-gold h-24" />
                  ) : (
                    <input type={field === 'price' || field === 'stock' ? 'number' : 'text'}
                      value={form[field]} onChange={(e) => setForm({ ...form, [field]: e.target.value })}
                      className="w-full border border-gray-200 p-3 outline-none focus:border-gold" />
                  )}
                </div>
              ))}
              <div>
                <label className="text-sm font-medium block mb-2">Metal</label>
                <select value={form.metal} onChange={(e) => setForm({ ...form, metal: e.target.value })}
                  className="w-full border border-gray-200 p-3 outline-none focus:border-gold">
                  {['Gold', 'Rose Gold', 'White Gold', 'Platinum', 'Silver'].map((m) => (
                    <option key={m} value={m}>{m}</option>
                  ))}
                </select>
              </div>
              <div>
                <label className="text-sm font-medium block mb-2">Category ID</label>
                <input type="text" value={form.category} onChange={(e) => setForm({ ...form, category: e.target.value })}
                  className="w-full border border-gray-200 p-3 outline-none focus:border-gold" placeholder="6a2ae99733fc872f405924d5" />
              </div>
              <div className="md:col-span-2 flex gap-4">
                <button type="submit" className="btn-primary">{edit ? 'Update' : 'Create'} Product</button>
                <button type="button" onClick={() => { setShowForm(false); setEdit(null); }} className="btn-outline">Cancel</button>
              </div>
            </form>
          </motion.div>
        )}

        <div className="bg-white card overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="bg-gray-50">
                <tr>
                  <th className="text-left p-4 font-semibold">Product</th>
                  <th className="text-left p-4 font-semibold">Price</th>
                  <th className="text-left p-4 font-semibold">Metal</th>
                  <th className="text-left p-4 font-semibold">Stock</th>
                  <th className="text-left p-4 font-semibold">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-100">
                {products.map((p) => (
                  <tr key={p._id} className="hover:bg-gray-50">
                    <td className="p-4">
                      <div className="flex items-center gap-3">
                        <img src={p.images?.[0] || '/images/img1.jpg'} alt="" className="w-12 h-12 object-cover" />
                        <span className="font-medium">{p.name}</span>
                      </div>
                    </td>
                    <td className="p-4">₹{p.price?.toLocaleString('en-IN')}</td>
                    <td className="p-4">{p.metal}</td>
                    <td className="p-4">{p.stock}</td>
                    <td className="p-4">
                      <div className="flex gap-2">
                        <button onClick={() => openEdit(p)} className="text-blue-500 hover:text-blue-700"><HiPencil /></button>
                        <button onClick={() => handleDelete(p._id)} className="text-red-500 hover:text-red-700"><HiTrash /></button>
                      </div>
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

export default AdminProducts;

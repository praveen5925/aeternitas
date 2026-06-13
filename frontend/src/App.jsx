import { Routes, Route } from 'react-router-dom';
import Navbar from './components/layout/Navbar';
import Footer from './components/layout/Footer';
import Home from './pages/Home';
import Products from './pages/Products';
import ProductDetails from './pages/ProductDetails';
import Cart from './pages/Cart';
import Checkout from './pages/Checkout';
import Login from './pages/Login';
import Register from './pages/Register';
import Wishlist from './pages/Wishlist';
import AdminDashboard from './pages/AdminDashboard';
import AdminProducts from './pages/AdminProducts';
import AdminOrders from './pages/AdminOrders';

function App() {
  return (
    <div className="min-h-screen bg-cream">
      <Navbar />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/products" element={<Products />} />
        <Route path="/products/:id" element={<ProductDetails />} />
        <Route path="/cart" element={<Cart />} />
        <Route path="/checkout" element={<Checkout />} />
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
        <Route path="/wishlist" element={<Wishlist />} />
        <Route path="/admin" element={<AdminDashboard />} />
        <Route path="/admin/products" element={<AdminProducts />} />
        <Route path="/admin/orders" element={<AdminOrders />} />
        <Route path="/about" element={
          <div className="pt-28 min-h-screen flex items-center justify-center"><div className="text-center"><h1 className="font-serif text-4xl font-bold mb-4">About AETERNITAS</h1><p className="text-luxury/60 max-w-xl mx-auto">India's most trusted luxury jewellery brand, crafting timeless elegance since 1960.</p></div></div>
        } />
        <Route path="/contact" element={
          <div className="pt-28 min-h-screen flex items-center justify-center"><div className="text-center"><h1 className="font-serif text-4xl font-bold mb-4">Contact Us</h1><p className="text-luxury/60">Email: care@aeternitas.com<br />Phone: +91 1800-123-4567</p></div></div>
        } />
      </Routes>
      <Footer />
    </div>
  );
}

export default App;

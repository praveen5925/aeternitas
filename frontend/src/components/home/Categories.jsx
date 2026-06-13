import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';

const categories = [
  { name: 'Bridal Sets', image: '/images/img4.jpg', path: '/products?category=Bridal' },
  { name: 'Necklaces', image: '/images/img5.jpg', path: '/products?category=Necklaces' },
  { name: 'Earrings', image: '/images/img6.jpg', path: '/products?category=Earrings' },
  { name: 'Rings', image: '/images/img7.jpg', path: '/products?category=Rings' },
  { name: 'Bangles', image: '/images/img8.jpg', path: '/products?category=Bangles' },
  { name: 'Temple Jewelry', image: '/images/img9.jpg', path: '/products?category=Temple' },
  { name: 'Pearls', image: '/images/img10.jpg', path: '/products?category=Pearls' },
  { name: 'Diamond', image: '/images/img11.jpg', path: '/products?category=Diamond' },
];

function Categories() {
  return (
    <section className="py-20 bg-cream">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <p className="section-subtitle">Collections</p>
        <h2 className="section-title">Shop by Category</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
          {categories.map((cat, i) => (
            <motion.div key={cat.name} initial={{ opacity: 0, y: 30 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} transition={{ delay: i * 0.1 }}>
              <Link to={cat.path} className="group block relative overflow-hidden rounded-full w-40 h-40 mx-auto">
                <div className="w-full h-full rounded-full bg-cover bg-center transition-transform duration-500 group-hover:scale-110"
                  style={{ backgroundImage: `url(${cat.image})` }} />
                <div className="absolute inset-0 rounded-full bg-luxury/40 group-hover:bg-luxury/20 transition-all duration-300 flex items-center justify-center">
                  <span className="text-cream font-semibold text-sm uppercase tracking-[2px] text-center px-2">{cat.name}</span>
                </div>
                <div className="absolute inset-0 rounded-full ring-1 ring-gold/0 group-hover:ring-gold/50 ring-2 transition-all duration-500" />
              </Link>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default Categories;

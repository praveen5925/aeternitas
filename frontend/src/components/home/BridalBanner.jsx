import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';

function BridalBanner() {
  return (
    <section className="relative h-[60vh] overflow-hidden">
      <div className="absolute inset-0 bg-cover bg-center bg-fixed"
        style={{ backgroundImage: 'url(/images/img12.jpg)' }} />
      <div className="absolute inset-0 bg-gradient-to-r from-maroon-dark/90 via-maroon/70 to-transparent" />

      <motion.div initial={{ opacity: 0, x: -50 }} whileInView={{ opacity: 1, x: 0 }} viewport={{ once: true }}
        className="relative h-full flex items-center max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="max-w-xl">
          <p className="text-gold-light tracking-[6px] text-sm font-medium mb-4">Bridal Collection</p>
          <h2 className="font-serif text-4xl md:text-6xl font-bold text-cream leading-tight mb-6">
            For Your<br />
            <span className="text-gold">Special Day</span>
          </h2>
          <p className="text-cream/70 text-lg mb-8">Discover our exquisite bridal collection, crafted to make your wedding truly unforgettable.</p>
          <Link to="/products?category=Bridal" className="btn-maroon inline-block">Explore Bridal Collection</Link>
        </div>
      </motion.div>
    </section>
  );
}

export default BridalBanner;

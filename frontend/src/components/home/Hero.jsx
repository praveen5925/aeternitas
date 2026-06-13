import { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Link } from 'react-router-dom';

const slides = [
  {
    image: '/images/img1.jpg',
    title: 'Crafted For Eternity,',
    subtitle: 'Designed For Elegance',
    desc: 'Discover our exclusive bridal collection',
    btn1: 'Shop Collection',
    btn2: 'Explore Bridal',
  },
  {
    image: '/images/img2.jpg',
    title: 'Radiance Redefined,',
    subtitle: 'Shine Brighter',
    desc: 'Exquisite diamond pieces for every occasion',
    btn1: 'Diamond Collection',
    btn2: 'Shop Now',
  },
  {
    image: '/images/img3.jpg',
    title: 'Tradition Meets,',
    subtitle: 'Modern Luxury',
    desc: 'Handcrafted gold jewellery with contemporary designs',
    btn1: 'Gold Collection',
    btn2: 'View More',
  },
];

function Hero() {
  const [current, setCurrent] = useState(0);

  useEffect(() => {
    const t = setInterval(() => setCurrent((prev) => (prev + 1) % slides.length), 5000);
    return () => clearInterval(t);
  }, []);

  return (
    <section className="relative h-screen w-full overflow-hidden">
      <AnimatePresence mode="wait">
        <motion.div key={current} initial={{ opacity: 0, scale: 1.1 }} animate={{ opacity: 1, scale: 1 }} exit={{ opacity: 0 }} transition={{ duration: 1 }}
          className="absolute inset-0 bg-cover bg-center"
          style={{ backgroundImage: `url(${slides[current].image})` }} />
      </AnimatePresence>

      <div className="absolute inset-0 bg-gradient-to-r from-luxury/80 via-luxury/40 to-transparent" />

      <div className="relative h-full flex items-center max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <motion.div key={current} initial={{ opacity: 0, y: 50 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.8, delay: 0.3 }}
          className="max-w-2xl">
          <p className="text-gold tracking-[6px] text-sm font-medium mb-4">Luxury Jewellery</p>
          <h1 className="font-serif text-5xl md:text-7xl font-bold text-cream leading-tight">
            {slides[current].title}<br />
            <span className="text-gold">{slides[current].subtitle}</span>
          </h1>
          <p className="text-cream/70 text-lg mt-6 mb-10 max-w-lg">{slides[current].desc}</p>
          <div className="flex gap-4 flex-wrap">
            <Link to="/products" className="btn-primary">{slides[current].btn1}</Link>
            <Link to="/products?category=Bridal" className="btn-outline">{slides[current].btn2}</Link>
          </div>
        </motion.div>
      </div>

      <div className="absolute bottom-10 left-1/2 -translate-x-1/2 flex gap-3">
        {slides.map((_, i) => (
          <button key={i} onClick={() => setCurrent(i)}
            className={`h-1.5 rounded-full transition-all duration-300 ${i === current ? 'w-12 bg-gold' : 'w-4 bg-cream/30'}`} />
        ))}
      </div>
    </section>
  );
}

export default Hero;

import { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { HiStar, HiChevronLeft, HiChevronRight } from 'react-icons/hi';

const testimonials = [
  { name: 'Aditi Sharma', location: 'Mumbai', rating: 5, text: 'Absolutely stunning jewellery! The craftsmanship is beyond exceptional. My bridal set was the talk of the wedding.', image: '' },
  { name: 'Priya Patel', location: 'Delhi', rating: 5, text: 'The diamond necklace I purchased is breathtaking. The quality and service were impeccable. Highly recommend!', image: '' },
  { name: 'Ritu Singh', location: 'Jaipur', rating: 5, text: 'Aeternitas made my wedding shopping so special. Their collection is curated with such taste and elegance.', image: '' },
  { name: 'Neha Kapoor', location: 'Bangalore', rating: 4, text: 'Beautiful pieces with modern designs. The gold purity is guaranteed and the packaging is luxurious.', image: '' },
];

function Testimonials() {
  const [current, setCurrent] = useState(0);

  const next = () => setCurrent((prev) => (prev + 1) % testimonials.length);
  const prev = () => setCurrent((prev) => (prev - 1 + testimonials.length) % testimonials.length);

  return (
    <section className="py-20 bg-gradient-to-br from-maroon to-maroon-dark">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <p className="text-gold-light tracking-[6px] text-sm font-medium mb-2">Testimonials</p>
        <h2 className="font-serif text-4xl font-bold text-cream mb-16">What Our Customers Say</h2>

        <div className="relative">
          <AnimatePresence mode="wait">
            <motion.div key={current} initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -20 }} transition={{ duration: 0.5 }}>
              <div className="w-20 h-20 rounded-full bg-gold/20 mx-auto mb-6 flex items-center justify-center text-3xl text-gold font-serif">
                {testimonials[current].name[0]}
              </div>
              <div className="flex justify-center gap-1 mb-6">
                {[...Array(testimonials[current].rating)].map((_, i) => (
                  <HiStar key={i} className="text-gold text-xl" />
                ))}
              </div>
              <p className="text-cream/80 text-lg md:text-xl italic leading-relaxed mb-8">&ldquo;{testimonials[current].text}&rdquo;</p>
              <p className="font-semibold text-gold text-lg">{testimonials[current].name}</p>
              <p className="text-cream/50 text-sm">{testimonials[current].location}</p>
            </motion.div>
          </AnimatePresence>

          <div className="flex justify-center gap-4 mt-10">
            <button onClick={prev} className="w-12 h-12 rounded-full border border-cream/30 flex items-center justify-center text-cream hover:bg-gold hover:text-luxury hover:border-gold transition-all">
              <HiChevronLeft />
            </button>
            <button onClick={next} className="w-12 h-12 rounded-full border border-cream/30 flex items-center justify-center text-cream hover:bg-gold hover:text-luxury hover:border-gold transition-all">
              <HiChevronRight />
            </button>
          </div>

          <div className="flex justify-center gap-2 mt-6">
            {testimonials.map((_, i) => (
              <button key={i} onClick={() => setCurrent(i)}
                className={`h-2 rounded-full transition-all duration-300 ${i === current ? 'w-8 bg-gold' : 'w-2 bg-cream/30'}`} />
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}

export default Testimonials;

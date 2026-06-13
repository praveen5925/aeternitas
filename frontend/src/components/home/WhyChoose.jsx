import { motion } from 'framer-motion';
import { HiShieldCheck, HiBadgeCheck, HiPencil, HiCreditCard, HiTruck } from 'react-icons/hi';

const features = [
  { icon: HiShieldCheck, title: 'Certified Diamonds', desc: 'Every diamond comes with IGI/GIA certification.' },
  { icon: HiBadgeCheck, title: 'Hallmarked Gold', desc: 'All gold jewellery is BIS hallmarked for purity.' },
  { icon: HiPencil, title: 'Handcrafted Designs', desc: 'Each piece is meticulously handcrafted by artisans.' },
  { icon: HiCreditCard, title: 'Secure Payments', desc: '100% secure payment gateway with encryption.' },
  { icon: HiTruck, title: 'Fast Delivery', desc: 'Complimentary insured shipping across India.' },
];

function WhyChoose() {
  return (
    <section className="py-20 bg-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <p className="section-subtitle">Why Aeternitas</p>
        <h2 className="section-title">Why Choose Us</h2>
        <div className="grid grid-cols-2 md:grid-cols-5 gap-8">
          {features.map((f, i) => (
            <motion.div key={f.title} initial={{ opacity: 0, y: 30 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} transition={{ delay: i * 0.1 }}
              className="text-center group">
              <div className="w-20 h-20 rounded-full bg-gold/10 mx-auto flex items-center justify-center mb-5 group-hover:bg-gold transition-colors duration-500">
                <f.icon className="text-3xl text-gold group-hover:text-white transition-colors duration-500" />
              </div>
              <h3 className="font-semibold text-lg mb-2">{f.title}</h3>
              <p className="text-sm text-luxury/60 leading-relaxed">{f.desc}</p>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default WhyChoose;

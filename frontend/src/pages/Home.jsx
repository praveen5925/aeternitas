import { motion } from 'framer-motion';
import Hero from '../components/home/Hero';
import Categories from '../components/home/Categories';
import Featured from '../components/home/Featured';
import BestSellers from '../components/home/BestSellers';
import WhyChoose from '../components/home/WhyChoose';
import BridalBanner from '../components/home/BridalBanner';
import Testimonials from '../components/home/Testimonials';
import Instagram from '../components/home/Instagram';

function Home() {
  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ duration: 0.5 }}>
      <Hero />
      <Categories />
      <Featured />
      <BestSellers />
      <WhyChoose />
      <BridalBanner />
      <Testimonials />
      <Instagram />
    </motion.div>
  );
}

export default Home;

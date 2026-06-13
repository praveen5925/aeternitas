import { motion } from 'framer-motion';
import { HiCamera } from 'react-icons/hi';

const posts = [
  { image: '/images/img1.jpg', likes: '12.5K' },
  { image: '/images/img2.jpg', likes: '8.3K' },
  { image: '/images/img3.jpg', likes: '15.2K' },
  { image: '/images/img4.jpg', likes: '9.7K' },
  { image: '/images/img5.jpg', likes: '11.4K' },
  { image: '/images/img6.jpg', likes: '6.8K' },
];

function Instagram() {
  return (
    <section className="py-20 bg-cream">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <p className="section-subtitle">Follow Us</p>
        <h2 className="section-title">@aeternitas on Instagram</h2>
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-2">
          {posts.map((post, i) => (
            <motion.div key={i} initial={{ opacity: 0 }} whileInView={{ opacity: 1 }} viewport={{ once: true }}
              className="group relative overflow-hidden aspect-square">
              <img src={post.image} alt=""
                className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110" />
              <div className="absolute inset-0 bg-luxury/60 opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex items-center justify-center flex-col gap-2">
                <HiCamera className="text-cream text-3xl" />
                <span className="text-cream text-sm font-semibold">{post.likes} likes</span>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default Instagram;

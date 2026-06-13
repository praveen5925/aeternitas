import { Link } from 'react-router-dom';
import { HiMail, HiPhone, HiLocationMarker } from 'react-icons/hi';

function Footer() {
  return (
    <footer className="bg-maroon-dark text-cream/80">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-10">
          <div>
            <h3 className="font-serif text-3xl text-gold font-bold tracking-[4px] mb-6">AETERNITAS</h3>
            <p className="text-sm leading-relaxed text-cream/60">India's most trusted luxury jewellery brand. Crafting timeless elegance since 1960.</p>
            <div className="flex gap-4 mt-6">
              {['FB', 'IG', 'YT', 'PT'].map((s) => (
                <span key={s} className="w-10 h-10 rounded-full border border-cream/20 flex items-center justify-center text-xs font-semibold text-cream/60 hover:border-gold hover:text-gold cursor-pointer transition-colors">
                  {s}
                </span>
              ))}
            </div>
          </div>

          <div>
            <h4 className="font-semibold text-cream text-lg mb-6">Quick Links</h4>
            <ul className="space-y-3">
              {['New Arrivals', 'Bridal Collection', 'Gold Jewellery', 'Diamond Collection', 'Gifts', 'Sale'].map((l) => (
                <li key={l}><Link to="#" className="text-sm text-cream/60 hover:text-gold transition-colors">{l}</Link></li>
              ))}
            </ul>
          </div>

          <div>
            <h4 className="font-semibold text-cream text-lg mb-6">Customer Care</h4>
            <ul className="space-y-3">
              {['Contact Us', 'Shipping Policy', 'Return & Exchange', 'FAQ', 'Size Guide', 'Care Instructions'].map((l) => (
                <li key={l}><Link to="#" className="text-sm text-cream/60 hover:text-gold transition-colors">{l}</Link></li>
              ))}
            </ul>
          </div>

          <div>
            <h4 className="font-semibold text-cream text-lg mb-6">Newsletter</h4>
            <p className="text-sm text-cream/60 mb-4">Subscribe for exclusive collections and offers.</p>
            <div className="flex">
              <input type="email" placeholder="Your email"
                className="w-full bg-white/10 text-cream px-4 py-3 text-sm outline-none placeholder:text-cream/30 border border-cream/20" />
              <button className="bg-gold text-luxury px-6 py-3 font-semibold text-sm hover:bg-gold-dark transition-colors">
                Subscribe
              </button>
            </div>
            <div className="mt-6 space-y-3">
              <p className="flex items-center gap-3 text-sm text-cream/60"><HiMail className="text-gold" /> care@aeternitas.com</p>
              <p className="flex items-center gap-3 text-sm text-cream/60"><HiPhone className="text-gold" /> +91 1800-123-4567</p>
              <p className="flex items-center gap-3 text-sm text-cream/60"><HiLocationMarker className="text-gold" /> Mumbai, India</p>
            </div>
          </div>
        </div>
      </div>
      <div className="border-t border-cream/10 py-6">
        <p className="text-center text-sm text-cream/40">&copy; 2026 AETERNITAS. All rights reserved.</p>
      </div>
    </footer>
  );
}

export default Footer;

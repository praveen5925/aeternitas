const mongoose = require('mongoose');

const productSchema = new mongoose.Schema({
  name: { type: String, required: true },
  slug: { type: String, unique: true },
  category: { type: mongoose.Schema.Types.ObjectId, ref: 'Category', required: true },
  images: [{ type: String }],
  description: { type: String, required: true },
  price: { type: Number, required: true },
  originalPrice: { type: Number },
  metal: { type: String, enum: ['Gold', 'Rose Gold', 'White Gold', 'Platinum', 'Silver'] },
  purity: { type: String },
  weight: { type: String },
  diamondCarat: { type: String },
  rating: { type: Number, default: 0 },
  numReviews: { type: Number, default: 0 },
  stock: { type: Number, default: 1 },
  isFeatured: { type: Boolean, default: false },
  isBestSeller: { type: Boolean, default: false },
}, { timestamps: true });

productSchema.pre('save', function (next) {
  this.slug = this.name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '');
  next();
});

module.exports = mongoose.model('Product', productSchema);

/**
 * Supported crops configuration for AI Crop Doctor.
 * Each crop includes the diseases we can detect in v1.
 */
export interface CropInfo {
  id: string;
  name: string;
  emoji: string;
  scientificName: string;
  diseaseCount: number;
  diseases: string[];
  status: 'active' | 'planned';
}

export const SUPPORTED_CROPS: CropInfo[] = [
  {
    id: 'cassava', name: 'Cassava', emoji: '🌿',
    scientificName: 'Manihot esculenta',
    diseaseCount: 4,
    diseases: ['Mosaic Disease', 'Brown Streak', 'Bacterial Blight', 'Green Mite'],
    status: 'active',
  },
  {
    id: 'maize', name: 'Maize', emoji: '🌽',
    scientificName: 'Zea mays',
    diseaseCount: 4,
    diseases: ['Fall Armyworm', 'Leaf Blight', 'Streak Virus', 'Rust'],
    status: 'active',
  },
  {
    id: 'rice', name: 'Rice', emoji: '🌾',
    scientificName: 'Oryza sativa',
    diseaseCount: 4,
    diseases: ['Blast', 'Brown Spot', 'Leaf Scald', 'Bacterial Blight'],
    status: 'planned',
  },
  {
    id: 'tomato', name: 'Tomato', emoji: '🍅',
    scientificName: 'Solanum lycopersicum',
    diseaseCount: 4,
    diseases: ['Early Blight', 'Late Blight', 'Leaf Curl', 'Bacterial Wilt'],
    status: 'planned',
  },
  {
    id: 'yam', name: 'Yam', emoji: '🥔',
    scientificName: 'Dioscorea rotundata',
    diseaseCount: 3,
    diseases: ['Anthracnose', 'Leaf Spot', 'Mosaic Virus'],
    status: 'planned',
  },
  {
    id: 'cowpea', name: 'Cowpea', emoji: '🫘',
    scientificName: 'Vigna unguiculata',
    diseaseCount: 3,
    diseases: ['Aphid Damage', 'Mosaic', 'Cercospora Leaf Spot'],
    status: 'planned',
  },
  {
    id: 'pepper', name: 'Pepper', emoji: '🌶️',
    scientificName: 'Capsicum annuum',
    diseaseCount: 3,
    diseases: ['Bacterial Spot', 'Anthracnose', 'Phytophthora'],
    status: 'planned',
  },
  {
    id: 'plantain', name: 'Plantain', emoji: '🍌',
    scientificName: 'Musa paradisiaca',
    diseaseCount: 3,
    diseases: ['Black Sigatoka', 'Bunchy Top', 'Panama Disease'],
    status: 'planned',
  },
];

export const CROP_BY_ID = Object.fromEntries(SUPPORTED_CROPS.map(c => [c.id, c]));

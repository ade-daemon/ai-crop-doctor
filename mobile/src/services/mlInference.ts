/**
 * On-device ML inference service using TensorFlow Lite.
 * Runs crop disease classification entirely offline.
 */

// TODO: Import TFLite React Native bindings
// import { TensorFlowLite } from '@fugood/react-native-tflite';

export interface DiagnosisResult {
  disease: string;
  crop: string;
  confidence: number;
  severity: string;
  description: string;
  treatment: string[];
  localInputs: string[];
  prevention: string[];
}

const MODEL_PATH = 'crop_disease_v1.tflite';
const INPUT_SIZE = 224;
const CONFIDENCE_THRESHOLD = 0.65;

let isModelLoaded = false;

/**
 * Load the TFLite model into memory.
 * Should be called once during app initialization.
 */
export async function loadModel(): Promise<boolean> {
  try {
    // TODO: Implement actual TFLite model loading
    // await TensorFlowLite.loadModel(MODEL_PATH);
    isModelLoaded = true;
    console.log('[ML] Model loaded successfully');
    return true;
  } catch (error) {
    console.error('[ML] Failed to load model:', error);
    return false;
  }
}

/**
 * Preprocess an image for model inference.
 * Resizes to 224x224, normalizes pixel values to [0, 1].
 */
async function preprocessImage(imageUri: string): Promise<Float32Array> {
  // TODO: Implement actual image preprocessing
  // 1. Load image from URI
  // 2. Resize to INPUT_SIZE x INPUT_SIZE
  // 3. Convert to RGB float array
  // 4. Normalize to [0, 1]

  // Placeholder: return empty array
  return new Float32Array(INPUT_SIZE * INPUT_SIZE * 3);
}

/**
 * Run disease classification on a crop image.
 * Works entirely offline using the on-device TFLite model.
 */
export async function runDiagnosis(
  imageUri: string,
  cropType: string | null = null,
): Promise<DiagnosisResult> {
  if (!isModelLoaded) {
    await loadModel();
  }

  // Preprocess image
  const inputTensor = await preprocessImage(imageUri);

  // Run inference
  // TODO: Replace with actual TFLite inference
  // const output = await TensorFlowLite.run(inputTensor);

  // Mock result for development
  const mockResults: Record<string, DiagnosisResult> = {
    cassava: {
      disease: 'Cassava Mosaic Disease',
      crop: 'Cassava',
      confidence: 0.87,
      severity: 'Severe',
      description:
        'Cassava Mosaic Disease (CMD) is caused by geminiviruses transmitted by whiteflies. Infected plants show yellow/green mosaic patterns on leaves, leaf distortion, and stunted growth.',
      treatment: [
        'Remove and burn all infected plants immediately',
        'Apply neem oil spray (50ml neem oil + 10L water) to remaining plants every 7-10 days',
        'Plant resistant varieties (TME 419, TMS 30572) next season',
        'Source planting material only from certified disease-free plants',
      ],
      localInputs: ['Neem oil', 'CMD-resistant cassava stems (TME 419)', 'Soap for spray mix'],
      prevention: [
        'Always source planting material from certified disease-free sources',
        'Maintain field hygiene by removing volunteer cassava plants',
        'Practice crop rotation with non-host crops',
        'Control whitefly populations with neem-based sprays',
      ],
    },
    maize: {
      disease: 'Fall Armyworm Damage',
      crop: 'Maize',
      confidence: 0.82,
      severity: 'Severe',
      description:
        'Fall Armyworm (Spodoptera frugiperda) is an invasive pest that feeds on maize leaves, tassels, and developing cobs.',
      treatment: [
        'Scout and handpick larvae from whorls early morning',
        'Apply crushed neem seed spray (500g in 10L water, soak overnight)',
        'Sprinkle sand + wood ash mix (1:1) into affected plant whorls',
        'Encourage natural predators: do not kill wasps and ladybirds',
      ],
      localInputs: ['Neem seeds', 'Wood ash', 'Fine sand'],
      prevention: [
        'Plant early in the season to avoid peak armyworm pressure',
        'Intercrop with legumes (cowpea, groundnut)',
        'Destroy crop residues after harvest',
      ],
    },
  };

  return mockResults[cropType || 'cassava'] || mockResults.cassava;
}

/**
 * Store a diagnosis result locally for offline sync.
 */
export async function saveDiagnosisOffline(result: DiagnosisResult, imageUri: string): Promise<void> {
  // TODO: Save to local SQLite/MMKV storage
  // Include: result, imageUri, timestamp, GPS coordinates
  console.log('[ML] Diagnosis saved offline for later sync');
}

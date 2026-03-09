/**
 * DiagnosisScreen - Camera capture and image selection for crop diagnosis.
 */
import React, { useState } from 'react';
import { View, Text, TouchableOpacity, StyleSheet, Image, Alert, ActivityIndicator } from 'react-native';
import { COLORS } from '../constants/theme';
import { runDiagnosis } from '../services/mlInference';

export default function DiagnosisScreen({ navigation }: any) {
  const [imageUri, setImageUri] = useState<string | null>(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [selectedCrop, setSelectedCrop] = useState<string | null>(null);

  const handleTakePhoto = async () => {
    // TODO: Integrate react-native-camera or expo-camera
    // For now, show placeholder
    Alert.alert(
      'Camera',
      'Camera integration coming soon. Use "Pick from Gallery" for testing.',
    );
  };

  const handlePickImage = async () => {
    // TODO: Integrate react-native-image-picker
    // Placeholder for gallery picker
    Alert.alert('Gallery', 'Image picker integration coming soon.');
  };

  const handleAnalyze = async () => {
    if (!imageUri) {
      Alert.alert('No Image', 'Please take a photo or select an image first.');
      return;
    }

    setIsAnalyzing(true);
    try {
      const result = await runDiagnosis(imageUri, selectedCrop);
      navigation.navigate('Result', { result });
    } catch (error) {
      Alert.alert('Error', 'Failed to analyze image. Please try again.');
    } finally {
      setIsAnalyzing(false);
    }
  };

  const crops = ['Cassava', 'Maize', 'Rice', 'Tomato', 'Yam', 'Cowpea'];

  return (
    <View style={styles.container}>
      {/* Image Preview */}
      <View style={styles.imageContainer}>
        {imageUri ? (
          <Image source={{ uri: imageUri }} style={styles.previewImage} />
        ) : (
          <View style={styles.placeholder}>
            <Text style={styles.placeholderIcon}>🌿</Text>
            <Text style={styles.placeholderText}>
              Take a clear photo of the affected leaf or plant
            </Text>
          </View>
        )}
      </View>

      {/* Crop Selection */}
      <Text style={styles.label}>What crop is this? (optional)</Text>
      <View style={styles.cropRow}>
        {crops.map((crop) => (
          <TouchableOpacity
            key={crop}
            style={[
              styles.cropChip,
              selectedCrop === crop.toLowerCase() && styles.cropChipActive,
            ]}
            onPress={() =>
              setSelectedCrop(
                selectedCrop === crop.toLowerCase() ? null : crop.toLowerCase(),
              )
            }
          >
            <Text
              style={[
                styles.cropChipText,
                selectedCrop === crop.toLowerCase() && styles.cropChipTextActive,
              ]}
            >
              {crop}
            </Text>
          </TouchableOpacity>
        ))}
      </View>

      {/* Action Buttons */}
      <View style={styles.actions}>
        <TouchableOpacity style={styles.cameraButton} onPress={handleTakePhoto}>
          <Text style={styles.buttonText}>📷 Take Photo</Text>
        </TouchableOpacity>
        <TouchableOpacity style={styles.galleryButton} onPress={handlePickImage}>
          <Text style={styles.galleryButtonText}>🖼️ Gallery</Text>
        </TouchableOpacity>
      </View>

      {/* Analyze Button */}
      <TouchableOpacity
        style={[styles.analyzeButton, !imageUri && styles.analyzeButtonDisabled]}
        onPress={handleAnalyze}
        disabled={!imageUri || isAnalyzing}
      >
        {isAnalyzing ? (
          <ActivityIndicator color={COLORS.white} />
        ) : (
          <Text style={styles.analyzeButtonText}>🔍 Analyze Crop</Text>
        )}
      </TouchableOpacity>

      <Text style={styles.hint}>
        Tip: Get close to the affected leaf. Good lighting helps accuracy.
      </Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: COLORS.background, padding: 16 },
  imageContainer: {
    height: 250,
    backgroundColor: COLORS.white,
    borderRadius: 16,
    overflow: 'hidden',
    elevation: 3,
    marginBottom: 16,
  },
  previewImage: { width: '100%', height: '100%', resizeMode: 'cover' },
  placeholder: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  placeholderIcon: { fontSize: 48, marginBottom: 12 },
  placeholderText: { fontSize: 14, color: COLORS.gray, textAlign: 'center', paddingHorizontal: 40 },
  label: { fontSize: 14, fontWeight: '600', color: COLORS.darkText, marginBottom: 8 },
  cropRow: { flexDirection: 'row', flexWrap: 'wrap', gap: 8, marginBottom: 20 },
  cropChip: {
    paddingHorizontal: 14,
    paddingVertical: 8,
    borderRadius: 20,
    backgroundColor: COLORS.white,
    borderWidth: 1,
    borderColor: COLORS.border,
  },
  cropChipActive: { backgroundColor: COLORS.primary, borderColor: COLORS.primary },
  cropChipText: { fontSize: 13, color: COLORS.darkText },
  cropChipTextActive: { color: COLORS.white, fontWeight: '600' },
  actions: { flexDirection: 'row', gap: 12, marginBottom: 16 },
  cameraButton: {
    flex: 2,
    backgroundColor: COLORS.primary,
    paddingVertical: 14,
    borderRadius: 12,
    alignItems: 'center',
  },
  galleryButton: {
    flex: 1,
    backgroundColor: COLORS.white,
    paddingVertical: 14,
    borderRadius: 12,
    alignItems: 'center',
    borderWidth: 1,
    borderColor: COLORS.primary,
  },
  buttonText: { color: COLORS.white, fontWeight: 'bold', fontSize: 15 },
  galleryButtonText: { color: COLORS.primary, fontWeight: 'bold', fontSize: 15 },
  analyzeButton: {
    backgroundColor: COLORS.accent,
    paddingVertical: 16,
    borderRadius: 12,
    alignItems: 'center',
    marginBottom: 12,
  },
  analyzeButtonDisabled: { opacity: 0.5 },
  analyzeButtonText: { fontSize: 16, fontWeight: 'bold', color: COLORS.darkText },
  hint: { fontSize: 12, color: COLORS.gray, textAlign: 'center' },
});

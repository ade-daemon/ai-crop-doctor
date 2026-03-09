/**
 * ResultScreen - Displays diagnosis results with treatment recommendations.
 */
import React from 'react';
import { View, Text, ScrollView, TouchableOpacity, StyleSheet } from 'react-native';
import { COLORS } from '../constants/theme';

export default function ResultScreen({ route, navigation }: any) {
  const { result } = route.params || { result: null };

  // Mock result for development
  const diagnosis = result || {
    disease: 'Cassava Mosaic Disease',
    crop: 'Cassava',
    confidence: 0.87,
    severity: 'Severe',
    description: 'Cassava Mosaic Disease (CMD) is caused by geminiviruses transmitted by whiteflies. Infected plants show yellow/green mosaic patterns on leaves.',
    treatment: [
      'Remove and burn all infected plants immediately',
      'Apply neem oil spray (50ml neem oil + 10L water) to remaining plants',
      'Plant resistant varieties (TME 419, TMS 30572) next season',
      'Source planting material only from certified disease-free plants',
    ],
    localInputs: ['Neem oil', 'CMD-resistant cassava stems', 'Soap for spray mix'],
    prevention: [
      'Always source planting material from certified sources',
      'Practice crop rotation with non-host crops',
      'Control whitefly populations regularly',
    ],
  };

  const confidenceColor =
    diagnosis.confidence >= 0.8 ? COLORS.success :
    diagnosis.confidence >= 0.6 ? COLORS.warning : COLORS.error;

  return (
    <ScrollView style={styles.container}>
      {/* Diagnosis Header */}
      <View style={styles.header}>
        <View style={[styles.confidenceBadge, { backgroundColor: confidenceColor }]}>
          <Text style={styles.confidenceText}>
            {Math.round(diagnosis.confidence * 100)}% match
          </Text>
        </View>
        <Text style={styles.diseaseName}>{diagnosis.disease}</Text>
        <Text style={styles.cropName}>Crop: {diagnosis.crop}</Text>
        <View style={styles.severityRow}>
          <Text style={styles.severityLabel}>Severity: </Text>
          <Text style={[styles.severityValue, { color: COLORS.error }]}>
            {diagnosis.severity}
          </Text>
        </View>
      </View>

      {/* Description */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>About This Disease</Text>
        <Text style={styles.description}>{diagnosis.description}</Text>
      </View>

      {/* Treatment Steps */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Treatment Steps</Text>
        {diagnosis.treatment.map((step: string, index: number) => (
          <View key={index} style={styles.treatmentStep}>
            <View style={styles.stepNumber}>
              <Text style={styles.stepNumberText}>{index + 1}</Text>
            </View>
            <Text style={styles.stepText}>{step}</Text>
          </View>
        ))}
      </View>

      {/* Local Inputs */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>What You Need (Locally Available)</Text>
        <View style={styles.inputsRow}>
          {diagnosis.localInputs.map((input: string, index: number) => (
            <View key={index} style={styles.inputChip}>
              <Text style={styles.inputChipText}>{input}</Text>
            </View>
          ))}
        </View>
      </View>

      {/* Prevention */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Prevention Tips</Text>
        {diagnosis.prevention.map((tip: string, index: number) => (
          <Text key={index} style={styles.preventionTip}>• {tip}</Text>
        ))}
      </View>

      {/* Actions */}
      <TouchableOpacity style={styles.newDiagnosisButton} onPress={() => navigation.goBack()}>
        <Text style={styles.newDiagnosisText}>📷 Diagnose Another Crop</Text>
      </TouchableOpacity>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: COLORS.background },
  header: { backgroundColor: COLORS.white, padding: 20, alignItems: 'center', elevation: 2 },
  confidenceBadge: { paddingHorizontal: 16, paddingVertical: 6, borderRadius: 20, marginBottom: 12 },
  confidenceText: { color: COLORS.white, fontWeight: 'bold', fontSize: 13 },
  diseaseName: { fontSize: 22, fontWeight: 'bold', color: COLORS.darkText, textAlign: 'center' },
  cropName: { fontSize: 14, color: COLORS.gray, marginTop: 4 },
  severityRow: { flexDirection: 'row', marginTop: 8 },
  severityLabel: { fontSize: 14, color: COLORS.gray },
  severityValue: { fontSize: 14, fontWeight: 'bold' },
  section: { padding: 20 },
  sectionTitle: { fontSize: 16, fontWeight: 'bold', color: COLORS.darkText, marginBottom: 10 },
  description: { fontSize: 14, color: COLORS.darkText, lineHeight: 22 },
  treatmentStep: { flexDirection: 'row', marginBottom: 12, alignItems: 'flex-start' },
  stepNumber: {
    width: 28, height: 28, borderRadius: 14, backgroundColor: COLORS.primary,
    justifyContent: 'center', alignItems: 'center', marginRight: 12, marginTop: 2,
  },
  stepNumberText: { color: COLORS.white, fontWeight: 'bold', fontSize: 13 },
  stepText: { flex: 1, fontSize: 14, color: COLORS.darkText, lineHeight: 21 },
  inputsRow: { flexDirection: 'row', flexWrap: 'wrap', gap: 8 },
  inputChip: { backgroundColor: COLORS.lightGreen, paddingHorizontal: 14, paddingVertical: 8, borderRadius: 20 },
  inputChipText: { fontSize: 13, color: COLORS.primary, fontWeight: '500' },
  preventionTip: { fontSize: 14, color: COLORS.darkText, lineHeight: 24, marginBottom: 4 },
  newDiagnosisButton: {
    margin: 20, backgroundColor: COLORS.primary, paddingVertical: 16,
    borderRadius: 12, alignItems: 'center',
  },
  newDiagnosisText: { color: COLORS.white, fontWeight: 'bold', fontSize: 15 },
});

/**
 * HomeScreen - Landing screen with quick diagnosis access and recent activity.
 */
import React from 'react';
import { View, Text, TouchableOpacity, StyleSheet, ScrollView } from 'react-native';
import { COLORS, FONTS } from '../constants/theme';
import { SUPPORTED_CROPS } from '../constants/crops';

export default function HomeScreen({ navigation }: any) {
  return (
    <ScrollView style={styles.container}>
      {/* Hero Section */}
      <View style={styles.hero}>
        <Text style={styles.heroTitle}>AI Crop Doctor</Text>
        <Text style={styles.heroSubtitle}>
          Take a photo of your sick crop.{'\n'}Get instant diagnosis and treatment advice.
        </Text>
        <TouchableOpacity
          style={styles.diagnoseButton}
          onPress={() => navigation.navigate('Diagnose')}
        >
          <Text style={styles.diagnoseButtonText}>📷 Diagnose My Crop</Text>
        </TouchableOpacity>
      </View>

      {/* Supported Crops Grid */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Supported Crops</Text>
        <View style={styles.cropsGrid}>
          {SUPPORTED_CROPS.slice(0, 8).map((crop) => (
            <TouchableOpacity key={crop.id} style={styles.cropCard}>
              <Text style={styles.cropEmoji}>{crop.emoji}</Text>
              <Text style={styles.cropName}>{crop.name}</Text>
              <Text style={styles.cropDiseases}>{crop.diseaseCount} diseases</Text>
            </TouchableOpacity>
          ))}
        </View>
      </View>

      {/* Quick Stats */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Your Activity</Text>
        <View style={styles.statsRow}>
          <View style={styles.statCard}>
            <Text style={styles.statNumber}>0</Text>
            <Text style={styles.statLabel}>Diagnoses</Text>
          </View>
          <View style={styles.statCard}>
            <Text style={styles.statNumber}>0</Text>
            <Text style={styles.statLabel}>Crops Saved</Text>
          </View>
          <View style={styles.statCard}>
            <Text style={styles.statNumber}>0</Text>
            <Text style={styles.statLabel}>Pending Sync</Text>
          </View>
        </View>
      </View>

      {/* Offline Indicator */}
      <View style={styles.offlineBanner}>
        <Text style={styles.offlineText}>
          ✅ Works offline — diagnose crops without internet
        </Text>
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: COLORS.background },
  hero: {
    backgroundColor: COLORS.primary,
    padding: 30,
    alignItems: 'center',
    borderBottomLeftRadius: 24,
    borderBottomRightRadius: 24,
  },
  heroTitle: { fontSize: 28, fontWeight: 'bold', color: COLORS.white, marginBottom: 8 },
  heroSubtitle: { fontSize: 14, color: COLORS.lightGreen, textAlign: 'center', lineHeight: 22 },
  diagnoseButton: {
    backgroundColor: COLORS.accent,
    paddingHorizontal: 32,
    paddingVertical: 14,
    borderRadius: 30,
    marginTop: 20,
  },
  diagnoseButtonText: { fontSize: 16, fontWeight: 'bold', color: COLORS.darkText },
  section: { padding: 20 },
  sectionTitle: { fontSize: 18, fontWeight: 'bold', color: COLORS.darkText, marginBottom: 12 },
  cropsGrid: { flexDirection: 'row', flexWrap: 'wrap', gap: 10 },
  cropCard: {
    width: '23%',
    backgroundColor: COLORS.white,
    borderRadius: 12,
    padding: 10,
    alignItems: 'center',
    elevation: 2,
  },
  cropEmoji: { fontSize: 28, marginBottom: 4 },
  cropName: { fontSize: 11, fontWeight: '600', color: COLORS.darkText },
  cropDiseases: { fontSize: 9, color: COLORS.gray },
  statsRow: { flexDirection: 'row', gap: 12 },
  statCard: {
    flex: 1,
    backgroundColor: COLORS.white,
    borderRadius: 12,
    padding: 16,
    alignItems: 'center',
    elevation: 2,
  },
  statNumber: { fontSize: 24, fontWeight: 'bold', color: COLORS.primary },
  statLabel: { fontSize: 11, color: COLORS.gray, marginTop: 4 },
  offlineBanner: {
    margin: 20,
    padding: 12,
    backgroundColor: COLORS.lightGreen,
    borderRadius: 10,
    alignItems: 'center',
  },
  offlineText: { fontSize: 12, color: COLORS.primary, fontWeight: '500' },
});

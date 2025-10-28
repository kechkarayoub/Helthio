/**
 * Features Content
 * 
 * Versioned content for features modal
 */

import { ModalContent } from '../types';

export const featuresContent: Record<string, ModalContent> = {
  'v1.0.0': {
    id: 'features',
    title: 'Features',
    version: 'v1.0.0',
    lastUpdated: new Date('2024-01-01'),
    content: {
      hero: {
        title: 'Powerful Features for Healthcare Platforms',
        subtitle: 'Everything you need to manage, organize, and deliver healthcare services'
      },
      coreFeatures: {
        title: 'Core Features',
        items: [
          {
            title: 'Patient Management',
            description: 'Manage patient records, track medical histories, monitor health statistics, and organize healthcare activities with ease.',
            icon: 'team-management'
          },
          {
            title: 'Appointment Scheduling',
            description: 'Schedule patient appointments, medical consultations, and follow-up sessions. Send automated reminders and manage healthcare logistics seamlessly.',
            icon: 'calendar'
          },
          {
            title: 'Real-time Communication',
            description: 'Stay connected with secure messaging, patient notifications, and healthcare team communication. Never miss important medical updates.',
            icon: 'chat'
          },
          {
            title: 'Performance Analytics',
            description: 'Track detailed health statistics, analyze patient trends, and generate comprehensive reports for healthcare providers and patients.',
            icon: 'analytics'
          },
          {
            title: 'Treatment Management',
            description: 'Create and manage treatment plans with progress tracking, medication monitoring, and automated scheduling.',
            icon: 'documents'
          },
          {
            title: 'Mobile Application',
            description: 'Access all features on the go with our native mobile apps for iOS and Android devices.',
            icon: 'mobile'
          }
        ]
      },
      advancedFeatures: {
        title: 'Advanced Features',
        items: [
          {
            title: 'Real-time Health Monitoring',
            description: 'Real-time vital signs monitoring, live health updates, and instant medical alert notifications.',
            icon: 'clock'
          },
          {
            title: 'Third-party Integrations',
            description: 'Connect with popular health devices, medical systems, and healthcare platforms for seamless data integration.',
            icon: 'integration'
          },
          {
            title: 'Advanced Security',
            description: 'Enterprise-grade security with data encryption, secure authentication, and privacy controls.',
            icon: 'security'
          }
        ]
      },
      callToAction: {
        title: 'Ready to Get Started?',
        description: 'Join thousands of healthcare facilities already using Helthio to manage their patients and medical services.'
      }
    }
  }
};

export const getFeaturesContent = (version?: string): ModalContent => {
  const latestVersion = 'v1.0.0';
  return featuresContent[version || latestVersion];
};
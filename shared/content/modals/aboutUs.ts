/**
 * About Us Content
 * 
 * Versioned content for about us modal
 */

import { ModalContent } from '../types';

export const aboutUsContent: Record<string, ModalContent> = {
  'v1.0.0': {
    id: 'about-us',
    title: 'About Us',
    version: 'v1.0.0',
    lastUpdated: new Date('2024-01-01'),
    content: {
      hero: {
        title: 'Welcome to Helthio',
        subtitle: 'Your Digital Healthcare Platform'
      },
      mission: {
        title: 'Our Mission',
        text: 'At Helthio, we believe in revolutionizing healthcare through digital innovation. Our platform connects patients, doctors, clinics, laboratories, and pharmacies, providing seamless tools to manage medical records, streamline healthcare processes, and improve patient care through technology.'
      },
      features: {
        title: 'What We Offer',
        items: [
          {
            title: 'Patient Management',
            description: 'Comprehensive digital health records, appointment scheduling, and seamless patient identification through QR codes and unique patient codes.',
            icon: 'user-management'
          },
          {
            title: 'Healthcare Workflow',
            description: 'Streamline medical appointments, lab orders, radiology requests, and prescription management between doctors, patients, and healthcare providers.',
            icon: 'workflow'
          },
          {
            title: 'Digital Integration',
            description: 'Paperless healthcare processes with QR code identification, digital prescriptions, and seamless integration between clinics, laboratories, radiology centers, and pharmacies.',
            icon: 'integration'
          }
        ]
      },
      values: {
        title: 'Our Values',
        items: [
          {
            title: 'Excellence',
            description: 'Striving for the highest standards in healthcare delivery'
          },
          {
            title: 'Care',
            description: 'Putting patient well-being at the center of everything we do'
          },
          {
            title: 'Innovation',
            description: 'Using technology to enhance healthcare delivery and patient experience'
          },
          {
            title: 'Accessibility',
            description: 'Making healthcare services accessible to everyone, everywhere'
          }
        ]
      },
      contact: {
        title: 'Get in Touch',
        text: 'Have questions about our healthcare platform or want to learn more? We\'d love to hear from you! Contact our team for support, partnerships, or general inquiries about digital healthcare solutions.',
        email: '{supportEmail}'
      }
    }
  }
};

export const getAboutUsContent = (version?: string): ModalContent => {
  const latestVersion = 'v1.0.0';
  return aboutUsContent[version || latestVersion];
};
/**
 * Privacy Policy Content
 * 
 * Versioned content for privacy policy modal
 */

import { ModalContent } from '../types';

export const privacyPolicyContent: Record<string, ModalContent> = {
  'v1.0.0': {
    id: 'privacy-policy',
    title: 'Privacy Policy',
    version: 'v1.0.0',
    lastUpdated: new Date('2024-01-01'),
    content: {
      introduction: {
        title: 'Introduction',
        text: 'At {companyName}, we are committed to protecting your privacy and ensuring the security of your personal information. This Privacy Policy explains how we collect, use, disclose, and safeguard your information when you use our healthcare platform.'
      },
      informationWeCollect: {
        title: 'Information We Collect',
        personalInfo: {
          title: 'Personal Information',
          text: 'We may collect personal information that you voluntarily provide to us when you register for an account, create a profile, connect with healthcare providers, or contact us. This may include:',
          items: [
            'Name and contact information (email address, phone number)',
            'Profile information (age, medical credentials, specializations)',
            'Profile photos and other images you upload',
            'Location information (if you choose to share it)'
          ]
        },
        automaticInfo: {
          title: 'Automatically Collected Information',
          text: 'We automatically collect certain information when you access and use our platform:',
          items: [
            'Usage data and analytics',
            'Device information and browser type',
            'IP address and location data',
            'Cookies and similar tracking technologies'
          ]
        }
      },
      howWeUse: {
        title: 'How We Use Your Information',
        text: 'We use the information we collect for the following purposes:',
        items: [
          'To provide, operate, and maintain our platform',
          'To improve, personalize, and expand our services',
          'To communicate with you and provide customer support',
          'To help you connect with patients and healthcare providers',
          'To send you notifications about your account and activities',
          'To monitor and analyze usage patterns for security purposes',
          'To comply with legal obligations and protect our rights'
        ]
      },
      informationSharing: {
        title: 'Information Sharing and Disclosure',
        text: 'We do not sell, trade, or otherwise transfer your personal information to third parties without your consent, except in the following circumstances:',
        items: [
          'With your explicit consent',
          'With trusted service providers who assist us in operating our platform',
          'When required by law or to protect our rights and safety',
          'In connection with a business transfer or merger'
        ]
      },
      dataSecurity: {
        title: 'Data Security',
        text: 'We implement appropriate technical and organizational measures to protect your personal information against unauthorized access, alteration, disclosure, or destruction. However, no method of transmission over the internet or electronic storage is 100% secure.'
      },
      yourRights: {
        title: 'Your Privacy Rights',
        text: 'You have the following rights regarding your personal information:',
        items: [
          'Access and review your personal information',
          'Correct inaccurate or incomplete information',
          'Request deletion of your personal information',
          'Restrict or object to certain processing of your information',
          'Request data portability',
          'Withdraw consent where applicable'
        ]
      },
      cookies: {
        title: 'Cookies and Tracking Technologies',
        text: 'We use cookies and similar tracking technologies to enhance your experience on our platform. You can control cookie settings through your browser preferences.'
      },
      childrens: {
        title: "Children's Privacy",
        text: 'Our platform is not intended for children under 13 years of age. We do not knowingly collect personal information from children under 13. If you become aware that a child has provided us with personal information, please contact us.'
      },
      international: {
        title: 'International Data Transfers',
        text: 'Your information may be transferred to and processed in countries other than your own. We ensure appropriate safeguards are in place to protect your information in accordance with this Privacy Policy.'
      },
      changes: {
        title: 'Changes to This Privacy Policy',
        text: 'We may update this Privacy Policy from time to time. We will notify you of any material changes by posting the new Privacy Policy on this page and updating the "Last updated" date.'
      },
      contact: {
        title: 'Contact Us',
        text: 'If you have any questions about this Privacy Policy or our privacy practices, please contact us:',
        email: 'Email: {supportEmail}',
        address: 'Address: {companyAddress}'
      },
      footer: {
        text: 'By using {companyName}, you acknowledge that you have read and understood this Privacy Policy and agree to the collection and use of your information as described herein.'
      }
    }
  }
};

export const getPrivacyPolicyContent = (version?: string): ModalContent => {
  const latestVersion = 'v1.0.0';
  return privacyPolicyContent[version || latestVersion];
};
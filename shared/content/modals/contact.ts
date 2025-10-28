/**
 * Contact Content
 * 
 * Versioned content for contact modal
 */

import { ModalContent } from '../types';

export const contactContent: Record<string, ModalContent> = {
  'v1.0.0': {
    id: 'contact',
    title: 'Contact Us',
    version: 'v1.0.0',
    lastUpdated: new Date('2024-01-01'),
    content: {
      hero: {
        title: 'Get in Touch',
        subtitle: 'Have questions or need support? We\'re here to help! Send us a message and we\'ll get back to you as soon as possible.'
      },
      contactInfo: {
        title: 'Contact Information',
        items: [
          {
            type: 'email',
            title: 'Email Support',
            value: '{supportEmail}',
            description: 'Get help with your account, billing, or technical issues',
            icon: 'email'
          },
          {
            type: 'response-time',
            title: 'Response Time',
            value: 'Within 24 hours',
            description: 'We respond to all inquiries within one business day',
            icon: 'clock'
          },
          {
            type: 'support',
            title: 'Support Available',
            value: 'Monday - Friday, 9AM - 6PM EST',
            description: 'Our support team is here to help during business hours',
            icon: 'support'
          }
        ]
      },
      form: {
        title: 'Send us a Message',
        fields: [
          {
            name: 'name',
            label: 'Full Name',
            placeholder: 'Enter your full name',
            type: 'text',
            required: true
          },
          {
            name: 'email',
            label: 'Email Address',
            placeholder: 'Enter your email address',
            type: 'email',
            required: true
          },
          {
            name: 'subject',
            label: 'Subject',
            placeholder: 'Select a subject',
            type: 'select',
            required: true,
            options: [
              { value: 'support', label: 'Technical Support' },
              { value: 'billing', label: 'Billing & Account' },
              { value: 'feature', label: 'Feature Request' },
              { value: 'partnership', label: 'Partnership' },
              { value: 'other', label: 'Other' }
            ]
          },
          {
            name: 'message',
            label: 'Message',
            placeholder: 'Tell us how we can help you...',
            type: 'textarea',
            required: true,
            minLength: 10
          }
        ],
        submitText: 'Send Message',
        loadingText: 'Sending...',
        successTitle: 'Message Sent Successfully!',
        successMessage: 'Thank you for contacting us. We\'ll get back to you within 24 hours.'
      }
    }
  }
};

export const getContactContent = (version?: string): ModalContent => {
  const latestVersion = 'v1.0.0';
  return contactContent[version || latestVersion];
};
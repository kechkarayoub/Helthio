/**
 * Help Center Content
 * 
 * Versioned content for help center modal
 */

import { ModalContent } from '../types';

export const helpCenterContent: Record<string, ModalContent> = {
  'v1.0.0': {
    id: 'help-center',
    title: 'Help Center',
    version: 'v1.0.0',
    lastUpdated: new Date('2024-01-01'),
    content: {
      hero: {
        title: 'Help Center',
        subtitle: 'Search for help...'
      },
      categories: [
        {
          id: 'all',
          name: 'All Categories',
          description: 'Browse all help topics',
          icon: 'all'
        },
        {
          id: 'account',
          name: 'Account Settings',
          description: 'Account settings, profile management',
          icon: 'user'
        },
        {
          id: 'patients',
          name: 'Patients Management',
          description: 'Creating and managing patient records',
          icon: 'patients'
        },
        {
          id: 'technical',
          name: 'Troubleshooting',
          description: 'App problems, bugs, connectivity',
          icon: 'troubleshooting'
        },
        {
          id: 'billing',
          name: 'Billing & Payments',
          description: 'Subscriptions, payments, invoices',
          icon: 'billing'
        },
        {
          id: 'mobile',
          name: 'Getting Started',
          description: 'Getting started and setup guides',
          icon: 'mobile'
        }
      ],
      faqs: [
        // Account & Profile FAQs
        {
          id: 'account-1',
          category: 'account',
          question: 'How do I change my password?',
          answer: 'Go to your Account Settings, click on Security, and select Change Password. You will need to enter your current password and then create a new one.'
        },
        {
          id: 'account-2',
          category: 'account',
          question: 'How do I update my email address?',
          answer: 'In your Account Settings, go to Personal Information and click Edit next to your email address. You will need to verify the new email address before the change takes effect.'
        },
        {
          id: 'account-3',
          category: 'account',
          question: 'How do I delete my account?',
          answer: 'To delete your account, go to Account Settings, select Privacy & Security, and click Delete Account. Note that this action is permanent and cannot be undone.'
        },
        
        // Patients Management FAQs
        {
          id: 'patients-1',
          category: 'patients',
          question: 'How do I create a new patient record?',
          answer: 'Go to your dashboard and click Add Patient. Fill in the patient details including name, medical history, contact information, and initial assessment. Ensure all required medical information is properly documented.'
        },
        {
          id: 'patients-2',
          category: 'patients',
          question: 'How do I access patient records?',
          answer: 'You can access patient records through your healthcare dashboard. Use the search function to find specific patients or browse your patient list. All patient data is securely encrypted and HIPAA-compliant.'
        },
        {
          id: 'patients-3',
          category: 'patients',
          question: 'How do I manage patient medical records?',
          answer: 'In your patient management panel, you can view all medical records, update treatment plans, manage appointments, and track patient progress. All changes are automatically logged for audit purposes.'
        },
        
        // Technical Issues FAQs
        {
          id: 'technical-1',
          category: 'technical',
          question: 'The app is running slowly',
          answer: 'Try refreshing the page or restarting the app. Clear your browser cache and ensure you have a stable internet connection. If problems persist, try using a different browser or updating your current one.'
        },
        {
          id: 'technical-2',
          category: 'technical',
          question: 'I\'m not receiving notifications',
          answer: 'Check your notification settings to ensure they are enabled. Also verify your email address is correct and check your spam/junk folder. For mobile notifications, ensure the app has permission to send notifications.'
        },
        {
          id: 'technical-3',
          category: 'technical',
          question: 'I can\'t log into my account',
          answer: 'First, check that you are using the correct email and password. If you have forgotten your password, use the Forgot Password link. If issues persist, clear your browser cache or try a different browser.'
        },
        
        // Billing & Payments FAQs
        {
          id: 'billing-1',
          category: 'billing',
          question: 'What subscription plans are available?',
          answer: 'We offer Free, Premium, and Team plans. The Free plan includes basic features, Premium adds advanced analytics and priority support, while Team plans include additional management tools and higher limits.'
        },
        {
          id: 'billing-2',
          category: 'billing',
          question: 'What is your refund policy?',
          answer: 'We offer a 30-day money-back guarantee for all paid subscriptions. If you are not satisfied, contact our support team within 30 days of your purchase for a full refund.'
        },
        {
          id: 'billing-3',
          category: 'billing',
          question: 'How do I update my payment method?',
          answer: 'Go to your Account Settings, select Billing, and click Payment Methods. You can add a new card, update existing payment information, or set a different card as your primary payment method.'
        },
        
        // Getting Started FAQs
        {
          id: 'mobile-1',
          category: 'mobile',
          question: 'How do I create an account?',
          answer: 'To create an account, click on the Sign Up button in the top right corner of our homepage. Fill in your email, create a password, and verify your email address to get started.'
        },
        {
          id: 'mobile-2',
          category: 'mobile',
          question: 'How do I set up my profile?',
          answer: 'After creating your account, go to your profile settings to add your professional information, medical credentials, specializations, and profile picture. A complete profile helps patients and healthcare providers connect with you.'
        },
        
        // Privacy & Security FAQs
        {
          id: 'privacy-1',
          category: 'privacy',
          question: 'How do you protect my personal data?',
          answer: 'We use industry-standard encryption and security measures to protect your data. We never sell your personal information and only share data as outlined in our Privacy Policy.'
        },
        {
          id: 'privacy-2',
          category: 'privacy',
          question: 'Who can see my profile information?',
          answer: 'You can control your profile visibility in Privacy Settings. You can choose to make your profile public, visible to healthcare network members only, or completely private. All medical data remains confidential regardless of profile settings.'
        }
      ],
      contactSupport: {
        title: 'Need More Help?',
        description: 'Can\'t find what you\'re looking for? Our support team is here to help you with any questions or issues.',
        buttonText: 'Contact Support',
        email: '{supportEmail}'
      }
    }
  }
};

export const getHelpCenterContent = (version?: string): ModalContent => {
  const latestVersion = 'v1.0.0';
  return helpCenterContent[version || latestVersion];
};
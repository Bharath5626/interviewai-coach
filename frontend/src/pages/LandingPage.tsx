// LandingPage - public marketing/hero page

import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import { Video, BarChart3, Brain, Award, ArrowRight, CheckCircle } from 'lucide-react';
import Button from '../components/Button';
import Footer from '../components/Footer';

const features = [
  {
    icon: Video,
    title: 'Video Recording',
    description: 'Record your interview responses with our built-in video recorder. Practice as many times as you need.',
  },
  {
    icon: Brain,
    title: 'AI-Powered Analysis',
    description: 'Get instant feedback on your speech patterns, body language, and answer quality using advanced AI.',
  },
  {
    icon: BarChart3,
    title: 'Detailed Analytics',
    description: 'Track your progress over time with comprehensive analytics and performance metrics.',
  },
  {
    icon: Award,
    title: 'Personalized Coaching',
    description: 'Receive tailored recommendations to improve your interview skills and land your dream job.',
  },
];

const benefits = [
  'Practice with real interview questions',
  'Get AI feedback on speech clarity and pace',
  'Analyze body language and eye contact',
  'Track improvement over time',
  'Prepare for technical and behavioral interviews',
  'Boost confidence before the big day',
];

const LandingPage: React.FC = () => {
  const { user } = useAuth();

  return (
    <div className="bg-white">
      {/* Hero Section */}
      <section className="relative overflow-hidden bg-gradient-to-br from-primary-600 via-primary-700 to-primary-900 text-white">
        <div className="absolute inset-0 opacity-10" style={{ backgroundImage: 'linear-gradient(rgba(255,255,255,.3) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.3) 1px, transparent 1px)', backgroundSize: '40px 40px' }} />
        <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24 lg:py-32">
          <div className="text-center max-w-3xl mx-auto">
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold leading-tight">
              Ace Your Next Interview with{' '}
              <span className="text-accent-400">AI Coaching</span>
            </h1>
            <p className="mt-6 text-lg sm:text-xl text-primary-100 max-w-2xl mx-auto">
              Practice interview questions, record your responses, and get instant AI-powered
              feedback on your performance. Improve your skills and land your dream job.
            </p>
            <div className="mt-10 flex flex-col sm:flex-row items-center justify-center gap-4">
              {user ? (
                <Link to="/dashboard">
                  <Button size="lg">
                    Go to Dashboard <ArrowRight className="w-5 h-5 ml-2" />
                  </Button>
                </Link>
              ) : (
                <>
                  <Link to="/signup">
                    <Button size="lg">
                      Get Started Free <ArrowRight className="w-5 h-5 ml-2" />
                    </Button>
                  </Link>
                  <Link to="/login">
                    <Button variant="outline" size="lg" className="text-white border-white hover:bg-white hover:text-primary-700">
                      Sign In
                    </Button>
                  </Link>
                </>
              )}
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-neutral-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl font-bold text-neutral-900">
              Everything You Need to Prepare
            </h2>
            <p className="mt-4 text-lg text-neutral-600">
              Our AI-powered platform gives you the tools to practice, analyze, and improve.
            </p>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            {features.map((feature) => (
              <div
                key={feature.title}
                className="bg-white rounded-2xl p-8 shadow-md hover:shadow-lg transition-shadow border border-neutral-200"
              >
                <div className="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center mb-4">
                  <feature.icon className="w-6 h-6 text-primary-600" />
                </div>
                <h3 className="text-lg font-semibold text-neutral-900 mb-2">{feature.title}</h3>
                <p className="text-neutral-600 text-sm">{feature.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Benefits Section */}
      <section className="py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div>
              <h2 className="text-3xl font-bold text-neutral-900 mb-6">
                Why Choose InterviewAI Coach?
              </h2>
              <div className="space-y-4">
                {benefits.map((benefit) => (
                  <div key={benefit} className="flex items-center space-x-3">
                    <CheckCircle className="w-5 h-5 text-green-500 flex-shrink-0" />
                    <span className="text-neutral-700">{benefit}</span>
                  </div>
                ))}
              </div>
              <div className="mt-8">
                <Link to="/signup">
                  <Button>Start Practicing Now</Button>
                </Link>
              </div>
            </div>
            <div className="bg-gradient-to-br from-primary-50 to-primary-100 rounded-2xl p-8 lg:p-12">
              <div className="space-y-6">
                <div className="bg-white rounded-lg p-4 shadow-sm">
                  <div className="flex justify-between items-center mb-2">
                    <span className="text-sm font-medium text-neutral-600">Overall Score</span>
                    <span className="text-2xl font-bold text-primary-600">87/100</span>
                  </div>
                  <div className="w-full bg-neutral-200 rounded-full h-2">
                    <div className="bg-primary-600 h-2 rounded-full" style={{ width: '87%' }} />
                  </div>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div className="bg-white rounded-lg p-3 shadow-sm text-center">
                    <p className="text-sm text-neutral-500">Speech Clarity</p>
                    <p className="text-xl font-bold text-green-600">92%</p>
                  </div>
                  <div className="bg-white rounded-lg p-3 shadow-sm text-center">
                    <p className="text-sm text-neutral-500">Eye Contact</p>
                    <p className="text-xl font-bold text-yellow-600">78%</p>
                  </div>
                  <div className="bg-white rounded-lg p-3 shadow-sm text-center">
                    <p className="text-sm text-neutral-500">Confidence</p>
                    <p className="text-xl font-bold text-primary-600">85%</p>
                  </div>
                  <div className="bg-white rounded-lg p-3 shadow-sm text-center">
                    <p className="text-sm text-neutral-500">Content Quality</p>
                    <p className="text-xl font-bold text-green-600">90%</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="bg-primary-600 text-white py-16">
        <div className="max-w-4xl mx-auto px-4 text-center">
          <h2 className="text-3xl font-bold mb-4">Ready to Ace Your Interview?</h2>
          <p className="text-primary-100 text-lg mb-8">
            Join thousands of job seekers who improved their interview skills with AI coaching.
          </p>
          <Link to="/signup">
            <Button size="lg" className="bg-white text-primary-600 hover:bg-primary-50">
              Get Started for Free
            </Button>
          </Link>
        </div>
      </section>

      <Footer />
    </div>
  );
};

export default LandingPage;

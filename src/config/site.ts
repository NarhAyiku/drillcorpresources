/**
 * Central site configuration — single source of truth for brand, contact,
 * navigation, and service data used across pages and components.
 */

export const SITE = {
  name: 'DrillCorp Resources',
  shortName: 'DrillCorp',
  tagline: 'Partnering with Global Expertise. Delivering Local Value.',
  description:
    'DrillCorp Resources is a Ghanaian oil and gas consultancy partnering with world-class oilfield service companies to support drilling, downstream, and mining energy projects across Ghana and West Africa.',
  url: 'https://www.drillcorpresources.com',
  copyrightYear: 2026,
} as const;

export const CONTACT = {
  location: 'Accra, Ghana',
  phone: '+233 550 888 888',
  phoneHref: 'tel:+233550888888',
  email: 'drillcorp.resources@drillcorpresources.com',
  partnershipsEmail: 'partnerships@drillcorpresources.com',
  website: 'www.drillcorpresources.com',
} as const;

export const NAV_LINKS = [
  { label: 'Home', href: '/' },
  { label: 'About', href: '/about/' },
  { label: 'Services', href: '/services/' },
  { label: 'Voltaian Basin', href: '/voltaian-basin/' },
  { label: 'Partnerships', href: '/partnerships/' },
  { label: 'Contact', href: '/contact/' },
] as const;

/** Service-of-interest options for the contact form (FR-009). */
export const SERVICE_OPTIONS = [
  'Oil & Gas Consultancy',
  'Drilling Services Partnerships',
  'Fuel Marking & Authentication',
  'Fuel Supply Chain Monitoring',
  'Automatic Tank Gauging',
  'Mining Fuel Management',
  'Voltaian Basin Opportunity',
  'Strategic Partnership',
] as const;

export type Service = {
  slug: string;
  title: string;
  icon: string;
  summary: string;
  points: string[];
};

export const SERVICES: Service[] = [
  {
    slug: 'oil-gas-consultancy',
    title: 'Oil & Gas Consultancy',
    icon: 'consultancy',
    summary:
      'Advisory and business development support for companies operating or seeking opportunities in Ghana and West Africa.',
    points: [
      'Market entry strategy',
      'Local content advisory',
      'Regulatory & stakeholder engagement',
      'Business development support',
      'Project coordination',
      'Energy sector consulting',
    ],
  },
  {
    slug: 'drilling-services-partnerships',
    title: 'Drilling Services Partnerships',
    icon: 'rig',
    summary:
      'Partnering with international service providers to support drilling projects throughout Ghana and West Africa.',
    points: [
      'Mud logging',
      'Wireline logging',
      'Conventional coring',
      'Solids control',
      'Cementing services & accessories',
      'Drilling fluids',
      'Wellsite geology',
      'Directional drilling',
    ],
  },
  {
    slug: 'fuel-marking-authentication',
    title: 'Fuel Marking & Authentication',
    icon: 'fuel',
    summary:
      'Solutions to combat fuel adulteration, smuggling, product fraud and revenue losses.',
    points: [
      'National fuel marking programs',
      'Fuel authentication',
      'Product integrity verification',
      'Revenue protection programs',
      'Compliance support',
    ],
  },
  {
    slug: 'fuel-supply-chain-monitoring',
    title: 'Fuel Supply Chain Monitoring',
    icon: 'truck',
    summary:
      'Improving transparency and accountability across petroleum distribution networks.',
    points: [
      'Truck tracking',
      'Route monitoring',
      'Delivery verification',
      'Depot monitoring',
      'Fuel loss prevention',
      'Command centre solutions',
    ],
  },
  {
    slug: 'automatic-tank-gauging',
    title: 'Automatic Tank Gauging (ATG)',
    icon: 'gauge',
    summary:
      'Real-time visibility into fuel inventory and storage operations.',
    points: [
      'Tank level monitoring',
      'Water detection',
      'Leak detection',
      'Inventory reconciliation',
      'Remote monitoring dashboards',
    ],
  },
  {
    slug: 'mining-fuel-management',
    title: 'Mining Fuel Management',
    icon: 'mining',
    summary:
      'Solutions that help mining companies improve fuel visibility and reduce losses.',
    points: [
      'Fuel consumption monitoring',
      'Bowser tracking',
      'Tank monitoring',
      'Fleet monitoring',
      'Fuel analytics',
      'Theft prevention support',
    ],
  },
];

/** Priority partnership areas for the Voltaian Basin opportunity. */
export const VOLTAIAN_AREAS = [
  {
    title: 'Mud Logging',
    icon: 'consultancy',
    desc: 'Real-time geological and drilling monitoring solutions.',
  },
  {
    title: 'Wireline Logging',
    icon: 'gauge',
    desc: 'Advanced formation evaluation and reservoir characterization.',
  },
  {
    title: 'Conventional Coring',
    icon: 'rig',
    desc: 'Physical core retrieval for detailed formation analysis.',
  },
  {
    title: 'Solids Control',
    icon: 'fuel',
    desc: 'Efficient drilling fluid management and waste reduction.',
  },
  {
    title: 'Cementing Services & Accessories',
    icon: 'mining',
    desc: 'Well integrity solutions and specialized cementing technologies.',
  },
] as const;

/** Why partner with DrillCorp — home + partnerships feature set. */
export const WHY_PARTNER = [
  {
    title: 'Local Market Knowledge',
    icon: 'pin',
    desc: 'Deep understanding of the Ghanaian market and regulatory environment.',
  },
  {
    title: 'Industry Relationships',
    icon: 'people',
    desc: 'Established connections with operators, regulators, and contractors.',
  },
  {
    title: 'Local Content Support',
    icon: 'doc',
    desc: 'Guidance on meeting Ghana’s local content requirements.',
  },
  {
    title: 'Stakeholder Engagement',
    icon: 'people',
    desc: 'Trusted engagement with government and industry stakeholders.',
  },
  {
    title: 'Business Development',
    icon: 'chart',
    desc: 'Active market intelligence, tender monitoring, and lead generation.',
  },
  {
    title: 'Logistics Coordination',
    icon: 'truck',
    desc: 'On-the-ground logistics and operational support.',
  },
] as const;

export type Offer = {
  retailer: string;
  url: string;
  priceCents: number;
  currency: 'USD';
  condition: 'new'|'refurb'|'open_box';
  shipping?: string;
  availability?: string;
  seenAt: string; // ISO
  provenance?: { source: string; fetchedAt: string }[];
};

export type Product = {
  id: string;
  category: string;
  brand?: string;
  model?: string;
  name: string;
  specs?: Record<string, string|number|boolean>;
  offers: Offer[];
};

export type ReviewSummary = {
  productId: string;
  summary: string;
  pros: string[];
  cons: string[];
  sources: { name: string; url: string }[];
  updatedAt: string; // ISO
};

export type SearchResponse = {
  clarifiers?: Record<string, any>;
  top5: Product[];
  comparison: any;
  reviewSummaries: Record<string, ReviewSummary>;
  reasoning: Record<string, string>;
};

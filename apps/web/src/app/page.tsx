'use client';
import React, { useState } from 'react';
import { TopPicks } from './components/TopPicks';
import { ComparisonTable } from './components/ComparisonTable';
import { ReviewSummary } from './components/ReviewSummary';

export default function Page() {
  const [query, setQuery] = useState('55-inch 4K TV under $600');
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  async function runSearch() {
    setLoading(true);
    try {
      const res = await fetch('http://localhost:8000/search', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ raw_query: query })
      });
      const json = await res.json();
      setData(json);
    } catch (e) {
      console.error(e);
      setData({ error: 'Failed to fetch' });
    } finally {
      setLoading(false);
    }
  }

  return (
    <main style={{ padding: 24, maxWidth: 1200, margin: '0 auto' }}>
      <h1>Pikkie</h1>
      <div style={{ display: 'flex', gap: 8 }}>
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="What are you shopping for today?"
          style={{ flex: 1, padding: 12, fontSize: 16 }}
        />
        <button onClick={runSearch} style={{ padding: '12px 16px' }}>
          {loading ? 'Searching…' : 'Search'}
        </button>
      </div>

      {data?.top5 && (
        <>
          <TopPicks items={data.top5} reasoning={data.reasoning} />
          <ComparisonTable comparison={data.comparison} />
          {data.top5.map((p: any) => (
            <ReviewSummary key={p.id} product={p} summary={data.reviewSummaries[p.id]} />
          ))}
        </>
      )}
      {data?.error && <p style={{ color: 'crimson' }}>{data.error}</p>}
    </main>
  );
}

export function TopPicks({ items, reasoning }: { items: any[]; reasoning: Record<string, string>; }) {
  return (
    <section style={{ marginTop: 24 }}>
      <h2>Top 5</h2>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: 12 }}>
        {items.map((p) => (
          <div key={p.id} style={{ border: '1px solid #ddd', borderRadius: 8, padding: 12 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between' }}>
              <strong>{p.name}</strong>
              <span style={{ fontSize: 12, background: '#eef', padding: '2px 6px', borderRadius: 6 }}>{p.label}</span>
            </div>
            <div style={{ fontSize: 14, opacity: 0.8 }}>
              {p.brand} {p.model}
            </div>
            <div style={{ marginTop: 8 }}>
              {p.offers && p.offers[0] && (
                <>
                  <div><b>${(p.offers[0].priceCents/100).toFixed(2)}</b> — {p.offers[0].condition.replace('_','-')}</div>
                  <div style={{ fontSize: 12, opacity: 0.8 }}>{p.offers[0].availability} • {p.offers[0].shipping}</div>
                </>
              )}
            </div>
            <div style={{ marginTop: 8, fontSize: 12, color: '#444' }}>
              Why: {reasoning[p.id]}
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

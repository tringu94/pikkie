export function ReviewSummary({ product, summary }: { product: any; summary: any; }) {
  if (!summary) return null;
  return (
    <section style={{ marginTop: 16, borderTop: '1px solid #eee', paddingTop: 12 }}>
      <h3 style={{ margin: 0 }}>{product.name} — Review Summary</h3>
      <p style={{ marginTop: 6 }}>{summary.summary}</p>
      <div style={{ display: 'flex', gap: 24 }}>
        <div>
          <b>Pros</b>
          <ul>{(summary.pros||[]).map((p:string, i:number) => <li key={i}>{p}</li>)}</ul>
        </div>
        <div>
          <b>Cons</b>
          <ul>{(summary.cons||[]).map((c:string, i:number) => <li key={i}>{c}</li>)}</ul>
        </div>
      </div>
    </section>
  );
}

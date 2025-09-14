export function ComparisonTable({ comparison }: { comparison: any }) {
  if (!comparison) return null;
  const attrs = comparison.attributes || {};
  const keys = Object.keys(attrs);
  if (!keys.length) return null;

  // gather product ids from first row
  const productIds = Object.keys(attrs[keys[0]] || {});

  return (
    <section style={{ marginTop: 24 }}>
      <h2>Comparison</h2>
      <div style={{ overflowX: 'auto' }}>
        <table style={{ width: '100%', borderCollapse: 'collapse' }}>
          <thead>
            <tr>
              <th style={{ textAlign: 'left', borderBottom: '1px solid #ddd', padding: 8 }}>Attribute</th>
              {productIds.map(pid => (
                <th key={pid} style={{ textAlign: 'left', borderBottom: '1px solid #ddd', padding: 8 }}>{pid}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {keys.map(k => (
              <tr key={k}>
                <td style={{ borderBottom: '1px solid #eee', padding: 8 }}><b>{k}</b></td>
                {productIds.map(pid => (
                  <td key={pid} style={{ borderBottom: '1px solid #eee', padding: 8 }}>{String(attrs[k][pid] ?? '—')}</td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

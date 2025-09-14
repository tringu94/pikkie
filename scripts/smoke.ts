// simple smoke script (requires ts-node or transpile) — calls API /search
import fetch from 'node-fetch';

async function main() {
  const body = { raw_query: '55-inch 4K TV under $600' };
  const res = await fetch('http://localhost:8000/search', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body)
  });
  const json = await res.json();
  console.log(JSON.stringify(json, null, 2));
}
main().catch(console.error);

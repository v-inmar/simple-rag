<script lang="ts">
  import { onMount } from 'svelte';
  import Icon from './Icon.svelte';
  import './style.css';

  type Doc = {id:string; filename:string; format:string; chunk_count:number; indexed_at:string};
  type Citation = {number:number; filename:string; document_id:string; page:number|null; excerpt:string};
  type Answer = {answer:string; citations:Citation[]};
  let docs = $state<Doc[]>([]);
  let asking = $state(false);
  let online = $state(false);
  let configured = $state(true);
  let loading = $state(true);
  let dragging = $state(false);
  let busy = $state('');
  let errors = $state<string[]>([]);
  let question = $state('');
  let answer = $state<Answer>();
  let asked = $state('');
  let pending = $state(false);
  let askError = $state('');
  let picker = $state<HTMLInputElement>();

  async function api(path:string, options?:RequestInit) {
    const response = await fetch('/api/' + path, options);
    if (response.status === 204) return;
    const data = await response.json().catch(() => null);
    if (!response.ok || !data) throw new Error(data?.error?.message || 'Connection interrupted. Try again.');
    return data;
  }

  async function refresh() {
    loading = true;
    try {
      docs = (await api('documents')).documents;
      configured = (await api('health')).configured;
      online = true;
      if (answer?.citations.some(c => !docs.some(d => d.id === c.document_id))) answer = undefined;
    } catch {
      online = false;
    } finally { loading = false; }
  }
  onMount(() => { void refresh(); });

  async function upload(files:FileList|null) {
    if (!files || busy) return;
    const queue = Array.from(files);
    if (picker) picker.value = '';
    errors = [];
    for (const file of queue) {
      busy = 'Indexing ' + file.name;
      try {
        if (file.size > 10000000) throw new Error('Choose a file up to 10 MB.');
        const body = new FormData();
        body.set('file',file);
        await api('documents',{method:'POST',body});
      } catch (e) { errors.push(file.name + ' · ' + (e as Error).message); }
      await refresh();
    }
    busy = '';
  }

  async function remove(doc:Doc) {
    if (!confirm('Delete “' + doc.filename + '” and all its indexed content?')) return;
    busy = 'Deleting ' + doc.filename;
    errors = [];
    try { await api('documents/' + doc.id, {method:'DELETE'}); }
    catch (e) { errors.push((e as Error).message); }
    await refresh();
    busy = '';
  }

  async function ask() {
    if (!question.trim() || pending) return;
    askError = '';
    answer = undefined;
    pending = true;
    asked = question.trim();
    try {
      answer = await api('ask',{method:'POST',headers:{'Content-Type':'application/json'},
        body: JSON.stringify({question:asked})});
    } catch (e) { askError = (e as Error).message; }
    finally { pending = false; }
  }
</script>

<header>
  <div class="bar">
    <strong class="logo"><Icon name="mark"/>Simple RAG</strong>
    <nav>
      <button aria-pressed={!asking} onclick={()=>asking=false}><Icon name="library"/>Documents</button>
      <button aria-pressed={asking} onclick={()=>asking=true}><Icon name="ask"/>Ask</button>
    </nav>
    <span class={["connection", {offline:!online}]}><i></i>{online?'Local library':loading?'Connecting':'Offline'}</span>
  </div>
</header>

<main>
  <div class="eyebrow">MY WORKSPACE</div>
  <div class="title">
    <h1>{asking?'Ask your documents':'Document library'}</h1>
    <button class="outline" onclick={refresh} disabled={loading || !!busy}><Icon name="refresh"/>Refresh</button>
  </div>
  {#if !online && !loading}
    <p class="notice" role="alert">Couldn’t load your library. Check the local services and refresh.</p>
  {:else if !configured}
    <p class="notice">OpenAI key required for indexing and answers. Set <code>OPENAI_API_KEY</code> in <code>.env</code>, then run <code>docker compose up -d app</code>.</p>
  {/if}

  {#if !asking}
    <input hidden disabled={!!busy} bind:this={picker} type="file" multiple accept=".txt,.pdf,.md,.docx" onchange={()=>upload(picker?.files??null)} />
    <button class={["drop", {dragging}]} disabled={!!busy}
      ondragover={e=>{e.preventDefault(); dragging=true}}
      ondragleave={()=>dragging=false}
      ondrop={e=>{e.preventDefault();dragging=false;void upload(e.dataTransfer?.files??null)}}
      onclick={()=>picker?.click()}>
      <svg width="106" height="82" viewBox="0 0 106 82" aria-hidden="true">
        <path d="M12 27Q12 22 17 22H40L48 30H90V72H12Z" fill="#22755e"/>
        <g transform="rotate(-12 48 36)"><rect x="29" y="7" width="43" height="58" rx="4" fill="#ffd496" stroke="#92562f"/></g>
        <g transform="rotate(9 59 38)"><rect x="39" y="8" width="42" height="54" rx="4" fill="white" stroke="#245d50"/>
        <path d="M47 19H60M47 26H73M47 33H69" stroke="#68988a" stroke-width="2"/></g>
        <path d="M12 72L19 39Q20 36 24 36H93Q96 36 95 40L88 72Z" fill="#8bd6b6" stroke="#245d50"/>
        <path d="M54 63V46M47 53L54 46 61 53" fill="none" stroke="#144c3e" stroke-width="3" stroke-linecap="round"/>
      </svg>
      <span class="prompt">Drop files here or <u>browse files</u></span>
      <span>PDF, DOCX, TXT or MD · Up to 10 MB each</span>
    </button>
    <p class="privacy"><Icon name="shield"/>Original files are discarded. Text, filenames and search data stay in your local library. OpenAI receives text for indexing, and your questions with relevant excerpts for answers.</p>
    <div role="status">{busy}</div>
    {#each errors as error}<p role="alert" class="notice">{error}</p>{/each}
    <section>
      <h2>Documents <small>{docs.length} / 100</small></h2>
      {#each docs as doc (doc.id)}
        <article>
          <div class="file">{doc.format}</div>
          <div class="info"><strong>{doc.filename}</strong>
            <span>{doc.chunk_count} {doc.chunk_count===1?'chunk':'chunks'} · {new Date(doc.indexed_at).toLocaleDateString()}</span>
          </div>
          <span class="ready"><i></i>Ready</span>
          <button class="delete" disabled={!!busy || pending} aria-label={'Delete '+doc.filename} onclick={()=>remove(doc)}><Icon name="trash"/></button>
        </article>
      {:else}
        <div class="empty">{loading?'Loading documents…':online?'Your indexed documents will appear here.':'Library unavailable'}</div>
      {/each}
    </section>
  {:else}
    <p>Each question searches all {docs.length} indexed documents independently.</p>
    <form onsubmit={e=>{e.preventDefault(); void ask()}}>
      <textarea aria-label="Question" bind:value={question} placeholder="What would you like to find?" maxlength="2000" rows="4" required></textarea>
      <button class="submit" disabled={!question.trim() || pending}>{pending?'Searching…':'Ask question'}<Icon name="arrow"/></button>
    </form>
    {#if askError}<p class="notice" role="alert">{askError}</p>{/if}
    {#if answer}
      <section aria-live="polite">
        <h2>{asked}</h2><p class="answer">{answer.answer}</p>
        {#each answer.citations as c}
          <details>
            <summary>[{c.number}] {c.filename}{c.page?' · Page '+c.page:''}</summary>
            <p class="excerpt">{c.excerpt}</p>
          </details>
        {/each}
      </section>
    {/if}
  {/if}
</main>

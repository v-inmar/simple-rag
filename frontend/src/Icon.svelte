<script lang="ts">
  const paths = {
    library:'M4 4v16M9 4v16M14 5l5 14',
    ask:'M3 4h18v13H9l-5 4v-4H3z M8 10h8',
    refresh:'M20 5v6h-6 M4 19v-6h6 M20 11a8 8 0 0 0-15-3 M4 13a8 8 0 0 0 15 3',
    shield:'M12 2l8 3v6q0 7-8 11Q4 18 4 11V5z M9 12l2 2 4-5',
    trash:'M3 6h18 M9 6V3h6v3 M6 6l1 15h10l1-15 M10 10v7 M14 10v7',
    arrow:'M3 12h17M14 6l6 6-6 6',
    mark:'M3 5l9-3 9 3-9 4z M3 11l9 4 9-4 M3 17l9 4 9-4'
  };
  let {name}:{name:keyof typeof paths}=$props();
</script>
<svg aria-hidden="true" width={name==='mark'?30:18} height={name==='mark'?30:18} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d={paths[name]}/></svg>

<script lang="ts">
	import '#lib/global.css';
	import type { LayoutProps } from './$types';

	let { children }: LayoutProps = $props();
</script>

<svelte:head>
	
</svelte:head>

{@render children()}

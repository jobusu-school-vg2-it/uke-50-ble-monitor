<script lang="ts">
    import { onMount } from 'svelte';
    import {
        Chart,
        LineController,
        LineElement,
        PointElement,
        CategoryScale,
        LinearScale,
        Tooltip,
        Legend,
        Filler,
        type ChartConfiguration
    } from 'chart.js';

    Chart.register(
        LineController,
        LineElement,
        PointElement,
        CategoryScale,
        LinearScale,
        Tooltip,
        Legend,
        Filler
    );

    type Series = {
        label: string;
        data: number[];
        color?: string;
    };

    let {
        labels,
        series,
        height = 300,
        smooth = true,
        fill = false
    }: {
        labels: string[];
        series: Series[];
        height?: number;
        smooth?: boolean;
        fill?: boolean;
    } = $props();

    const palette = ['#4f46e5', '#059669', '#d97706', '#dc2626', '#0891b2'];

    let canvas: HTMLCanvasElement;
    let chart: Chart<'line'> | undefined;

    function buildDatasets() {
        return series.map((s, i) => {
            const color = s.color ?? palette[i % palette.length];
            return {
                label: s.label,
                data: s.data,
                borderColor: color,
                backgroundColor: color + '33', // ~20% opacity, used when fill is on
                tension: smooth ? 0.35 : 0,
                fill,
                pointRadius: 3
            };
        });
    }

    onMount(() => {
        const config: ChartConfiguration<'line'> = {
            type: 'line',
            data: { labels, datasets: buildDatasets() },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                interaction: { mode: 'index', intersect: false },
                scales: { y: { beginAtZero: true } }
            }
        };

        chart = new Chart(canvas, config);

        return () => chart?.destroy();
    });

    // Re-run whenever labels, series, smooth or fill change
    $effect(() => {
        if (!chart) return;
        chart.data.labels = labels;
        chart.data.datasets = buildDatasets();
        chart.update();
    });
</script>

<div class="wrapper" style:height="{height}px">
    <canvas bind:this={canvas}></canvas>
</div>

<style>
    .wrapper {
        position: relative;
    }
</style>

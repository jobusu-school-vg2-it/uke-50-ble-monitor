export function pad(number: number): string {
    return number.toString().padStart(2, '0');
}

export function dateToString(date: Date): string {
    return `${pad(date.getDay())}.${pad(date.getMonth() + 1)}.${date.getFullYear()}`;
}

export function timeToString(date: Date): string {
    return `${pad(hoursUtcToCet(date))}:${pad(date.getUTCMinutes())}`;
}

// TEMP
export function hoursUtcToCet(date: Date): number {
    return (date.getUTCHours() + 2) % 24;
}
export function pad(number: number): string {
    return number.toString().padStart(2, '0');
}

export function dateToString(date: Date): string {
    return `${pad(date.getDay())}.${pad(date.getMonth() + 1)}.${date.getFullYear()}`;
}

export function timeToString(date: Date): string {
    return `${pad(date.getHours())}:${pad(date.getMinutes())}`;
}
// The editor can review a new render offline. Clean checkouts and the static
// site stream the published cut. Only the MP4s are hosted separately.
export function videoUrl(filename) {
  const override = import.meta.env.PUBLIC_FILM_BASE
  if (override) return override.replace(/\/+$/, '') + '/' + filename
  if (import.meta.env.DEV && __LOCAL_FILMS__.includes(filename)) {
    return import.meta.env.BASE_URL.replace(/\/$/, '') + '/films/' + filename
  }
  return 'https://chalkmile-media.pages.dev/films/' + filename
}

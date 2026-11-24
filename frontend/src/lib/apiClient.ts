// Cliente de la API de NexoLab (/api/v1, sección 13).
// Usa la sesión de Django. D-59: la llave de la sesión viaja en la cabecera X-Session-Key y se guarda en
// sessionStorage, que es propio de cada pestaña; así cada pestaña puede tener su propio usuario. En las peticiones
// que modifican datos, se agrega el token CSRF que Django dejó en la cookie "csrftoken".

const API_BASE = '/api/v1'

export class ApiError extends Error {
  readonly status: number
  // Cuerpo de la respuesta de error, por ejemplo { detail, code } o { campo: ['mensaje'] }.
  readonly data: Record<string, unknown>

  constructor(status: number, data: Record<string, unknown>) {
    super(typeof data.detail === 'string' ? data.detail : `Error ${status}`)
    this.status = status
    this.data = data
  }
}

// D-47: el backend responde 401 cuando la sesión ya no existe (venció o se cerró). AuthProvider registra aquí qué
// hacer: olvidar al usuario y llevarlo al login. Las rutas de la propia sesión no cuentan como "venció".
let sessionExpiredHandler: (() => void) | null = null
const SESSION_PATHS = ['/auth/me', '/auth/login', '/auth/logout']

export function setSessionExpiredHandler(handler: (() => void) | null) {
  sessionExpiredHandler = handler
}

const SESSION_HEADER = 'X-Session-Key'
const SESSION_STORAGE_KEY = 'nexolab.sessionKey'

function readSessionKey(): string | null {
  try {
    return sessionStorage.getItem(SESSION_STORAGE_KEY)
  } catch {
    return null
  }
}

// El backend devuelve la llave vigente en cada respuesta; vacía cuando la sesión terminó.
function saveSessionKey(key: string) {
  try {
    if (key) sessionStorage.setItem(SESSION_STORAGE_KEY, key)
    else sessionStorage.removeItem(SESSION_STORAGE_KEY)
  } catch {
    // Sin almacenamiento (por ejemplo, bloqueado por el navegador): la sesión no se conserva al recargar.
  }
}

function readCookie(name: string): string | null {
  const match = document.cookie.split('; ').find((cookie) => cookie.startsWith(`${name}=`))
  return match ? decodeURIComponent(match.split('=')[1]) : null
}

// Pide la cookie CSRF si todavía no existe (por ejemplo, antes del login).
async function ensureCsrfCookie(): Promise<void> {
  if (!readCookie('csrftoken')) await fetch(`${API_BASE}/auth/csrf`, { credentials: 'same-origin' })
}

export async function apiRequest<T>(path: string, options: { method?: string; body?: unknown } = {}): Promise<T> {
  const method = options.method ?? 'GET'
  const headers: Record<string, string> = { Accept: 'application/json' }
  const sessionKey = readSessionKey()
  if (sessionKey) headers[SESSION_HEADER] = sessionKey

  if (method !== 'GET') {
    await ensureCsrfCookie()
    headers['X-CSRFToken'] = readCookie('csrftoken') ?? ''
  }
  if (options.body !== undefined) headers['Content-Type'] = 'application/json'

  const response = await fetch(`${API_BASE}${path}`, {
    method,
    headers,
    credentials: 'same-origin',
    body: options.body === undefined ? undefined : JSON.stringify(options.body),
  })

  const newSessionKey = response.headers.get(SESSION_HEADER)
  if (newSessionKey !== null) saveSessionKey(newSessionKey)

  if (response.status === 401 && !SESSION_PATHS.includes(path)) sessionExpiredHandler?.()
  if (response.status === 204) return undefined as T
  const data = await response.json().catch(() => ({}))
  if (!response.ok) throw new ApiError(response.status, data)
  return data as T
}

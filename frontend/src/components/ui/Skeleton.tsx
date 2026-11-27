function Skeleton({ className = '' }: { className?: string }) {
  return <div className={`animate-pulse rounded bg-skeleton ${className}`} aria-hidden />
}

export default Skeleton

function StatCard({ title, value, color }) {
  return (
    <div className="col-md-6 col-lg-3 mb-4">
      <div className="card shadow-sm border-0 h-100">
        <div className="card-body">
          <h6 className="text-muted">{title}</h6>

          <h2 className={`text-${color} fw-bold mb-0`}>
            {value}
          </h2>
        </div>
      </div>
    </div>
  )
}

export default StatCard
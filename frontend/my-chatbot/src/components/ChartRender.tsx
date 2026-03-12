import {
  PieChart,
  Pie,
  Tooltip,
  Legend,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  ResponsiveContainer,
  ScatterChart,
  Scatter,
  Cell
} from "recharts";

const COLORS = [
  "#6366f1",
  "#22c55e",
  "#f59e0b",
  "#ef4444",
  "#06b6d4",
  "#8b5cf6",
  "#ec4899",
  "#14b8a6",
  "#f97316"
];

type ChartResponse = {
  format: "pie" | "bar" | "hist" | "scatter";
  x_axis: string;
  y_axis: string;
  data: any[];
};

type ChartRendererProps = {
  response: ChartResponse | null;
};

export default function ChartRenderer({ response }: ChartRendererProps) {
  if (!response) return null;

  const { format, data, x_axis, y_axis } = response;

  if (!data || data.length === 0) return null;

  const containerStyle = {
    width: "650px",
    height: "420px"
  };

  // PIE
  if (format === "pie") {
    return (
      <div style={containerStyle}>
        <ResponsiveContainer width="100%" height="100%">
          <PieChart>
            <Pie
              data={data}
              dataKey={y_axis}
              nameKey={x_axis}
              outerRadius={150}
              label
            >
              {data.map((entry, index) => (
                <Cell
                  key={`cell-${index}`}
                  fill={COLORS[index % COLORS.length]}
                />
              ))}
            </Pie>
            <Tooltip />
            <Legend />
          </PieChart>
        </ResponsiveContainer>
      </div>
    );
  }

  // BAR
  if (format === "bar") {
    return (
      <div style={containerStyle}>
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={data}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey={x_axis} />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey={y_axis} fill="#6366f1" />
          </BarChart>
        </ResponsiveContainer>
      </div>
    );
  }

  // HISTOGRAM
  if (format === "hist") {
    return (
      <div style={containerStyle}>
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={data}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey={x_axis} />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey={y_axis} fill="#22c55e" />
          </BarChart>
        </ResponsiveContainer>
      </div>
    );
  }

  // SCATTER
  if (format === "scatter") {
    return (
      <div style={containerStyle}>
        <ResponsiveContainer width="100%" height="100%">
          <ScatterChart margin={{ top: 20, right: 20, bottom: 20, left: 20 }}>
            <CartesianGrid strokeDasharray="3 3" />

            <XAxis
              type="number"
              dataKey={x_axis}
              name={x_axis}
            />

            <YAxis
              type="number"
              dataKey={y_axis}
              name={y_axis}
            />

            <Tooltip cursor={{ strokeDasharray: "3 3" }} />

            <Scatter data={data} fill="#6366f1" />
          </ScatterChart>
        </ResponsiveContainer>
      </div>
    );
  }

  return <div>No visualization available</div>;
}
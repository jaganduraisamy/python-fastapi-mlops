// Concurrent POST /posts load test.
// Run: k6 run 03_database/load_test.js            (server must be running)
// More users: k6 run -e VUS=100 03_database/load_test.js
import http from "k6/http";
import { check } from "k6";

const VUS = Number(__ENV.VUS || 50);

export const options = {
  stages: [
    { duration: "10s", target: VUS }, // ramp up
    { duration: "20s", target: VUS }, // hold
    { duration: "5s", target: 0 }, // ramp down
  ],
  thresholds: {
    http_req_failed: ["rate<0.01"], // under 1% errors
    http_req_duration: ["p(95)<500"], // 95% faster than 500 ms
  },
};

export default function () {
  const body = JSON.stringify({ title: `load ${__VU}-${__ITER}`, content: "k6" });
  const res = http.post("http://127.0.0.1:8000/posts", body, {
    headers: { "Content-Type": "application/json" },
  });
  check(res, { "status 201": (r) => r.status === 201 });
}

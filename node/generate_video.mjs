// Async Seedance 2.5 Node.js / ESM starter
// Interactive builder: https://seeddance2.app/seedance-2-5-api
const ENDPOINT = process.env.SEEDANCE_API_ENDPOINT ?? "https://api.seeddance2.app/v1/videos/generations";
const headers = { Authorization: `Bearer ${process.env.SEEDANCE_API_KEY}`, "Content-Type": "application/json" };
const payload = {
  model: "seedance-2.5",
  content: [{ type: "text", text: "Cinematic aerial tracking shot over misty mountain ridges at sunrise, native ambient audio." }],
  resolution: "4k", ratio: "16:9", duration: 15, generate_audio: true, watermark: false,
};
const { id } = await (await fetch(ENDPOINT, { method: "POST", headers, body: JSON.stringify(payload) })).json();
while (true) {
  const job = await (await fetch(`${ENDPOINT}/${id}`, { headers })).json();
  if (job.status === "succeeded") { console.log("Video URL:", job.output.video_url); break; }
  if (job.status === "failed") throw new Error(job.error ?? "Failed");
  await new Promise((r) => setTimeout(r, 5000));
}

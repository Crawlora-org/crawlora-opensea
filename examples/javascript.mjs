import { OpenSeaClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new OpenSeaClient({ apiKey });

  const collection = await client.collection({ slug: "cryptopunks" });
  console.log("collection", collection);
  const rankings = await client.rankings({ limit: 3 });
  console.log("rankings", rankings);

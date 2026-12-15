import { OpenSeaClient } from "../src/index.js";

const client = new OpenSeaClient({ apiKey: "test-key" });
void client.collection({"slug": "sample"});
void client.request("opensea-collection", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("opensea-collection", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("opensea-collection", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.collection({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("opensea-collection", {"slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("opensea-collection", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.activity();
void client.request("opensea-activity");
// @ts-expect-error The selected operation requires its documented params.
void client.collection();

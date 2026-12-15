package net.crawlora.opensea;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the OpenSea endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 36;
    public static final List<String> OPERATION_IDS = List.of(
            "opensea-activity",
            "opensea-categories",
            "opensea-chains",
            "opensea-collection",
            "opensea-collection-activity",
            "opensea-collection-best-deals",
            "opensea-collection-chart",
            "opensea-collection-depth",
            "opensea-collection-holders",
            "opensea-collection-items",
            "opensea-collection-offers",
            "opensea-collection-rarest-items",
            "opensea-collection-search-items",
            "opensea-collection-social-proof",
            "opensea-collection-top-sales",
            "opensea-collection-trait-offers",
            "opensea-collection-traits",
            "opensea-collections",
            "opensea-drops",
            "opensea-item",
            "opensea-item-activity",
            "opensea-item-chart",
            "opensea-item-depth",
            "opensea-item-listings",
            "opensea-item-offers",
            "opensea-item-owners",
            "opensea-most-watched",
            "opensea-profile",
            "opensea-profile-activity",
            "opensea-profile-collections",
            "opensea-profile-created",
            "opensea-profile-items",
            "opensea-profile-search-items",
            "opensea-rankings",
            "opensea-search-collections",
            "opensea-top-movers"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("opensea-activity", new Operation("opensea-activity", "GET", "/opensea/activity", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("event_types", new Param("event_types", "query", false, "string", List.of("SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"), "csv"))), List.of("application/json")));
        operations.put("opensea-categories", new Operation("opensea-categories", "GET", "/opensea/categories", Map.of(), List.of("application/json")));
        operations.put("opensea-chains", new Operation("opensea-chains", "GET", "/opensea/chains", Map.of(), List.of("application/json")));
        operations.put("opensea-collection", new Operation("opensea-collection", "GET", "/opensea/collection/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-activity", new Operation("opensea-collection-activity", "GET", "/opensea/collection/{slug}/activity", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("event_types", new Param("event_types", "query", false, "string", List.of("SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-best-deals", new Operation("opensea-collection-best-deals", "GET", "/opensea/collection/{slug}/best-deals", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-chart", new Operation("opensea-collection-chart", "GET", "/opensea/collection/{slug}/chart", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("metric", new Param("metric", "query", false, "string", List.of("floor_price", "volume"), "csv")), Map.entry("timeframe", new Param("timeframe", "query", false, "string", List.of("ONE_HOUR", "ONE_DAY", "SEVEN_DAYS", "THIRTY_DAYS", "ALL_TIME"), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-depth", new Operation("opensea-collection-depth", "GET", "/opensea/collection/{slug}/depth", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-holders", new Operation("opensea-collection-holders", "GET", "/opensea/collection/{slug}/holders", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("sort_direction", new Param("sort_direction", "query", false, "string", List.of("ASC", "DESC"), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-items", new Operation("opensea-collection-items", "GET", "/opensea/collection/{slug}/items", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("PRICE", "LAST_SALE_DATE", "RARITY", "CREATED_DATE"), "csv")), Map.entry("sort_direction", new Param("sort_direction", "query", false, "string", List.of("ASC", "DESC"), "csv")), Map.entry("listed_only", new Param("listed_only", "query", false, "boolean", List.of(), "csv")), Map.entry("traits", new Param("traits", "query", false, "string", List.of(), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "number", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "number", List.of(), "csv")), Map.entry("min_rarity", new Param("min_rarity", "query", false, "integer", List.of(), "csv")), Map.entry("max_rarity", new Param("max_rarity", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-offers", new Operation("opensea-collection-offers", "GET", "/opensea/collection/{slug}/offers", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("sort_direction", new Param("sort_direction", "query", false, "string", List.of("ASC", "DESC"), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-rarest-items", new Operation("opensea-collection-rarest-items", "GET", "/opensea/collection/{slug}/rarest-items", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-search-items", new Operation("opensea-collection-search-items", "GET", "/opensea/collection/{slug}/search-items", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-social-proof", new Operation("opensea-collection-social-proof", "GET", "/opensea/collection/{slug}/social-proof", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-top-sales", new Operation("opensea-collection-top-sales", "GET", "/opensea/collection/{slug}/top-sales", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-trait-offers", new Operation("opensea-collection-trait-offers", "GET", "/opensea/collection/{slug}/trait-offers", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("sort_direction", new Param("sort_direction", "query", false, "string", List.of("ASC", "DESC"), "csv"))), List.of("application/json")));
        operations.put("opensea-collection-traits", new Operation("opensea-collection-traits", "GET", "/opensea/collection/{slug}/traits", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-collections", new Operation("opensea-collections", "GET", "/opensea/collections", Map.ofEntries(Map.entry("slugs", new Param("slugs", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-drops", new Operation("opensea-drops", "GET", "/opensea/drops", Map.ofEntries(Map.entry("type", new Param("type", "query", false, "string", List.of("UPCOMING", "RECENTLY_MINTED"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-item", new Operation("opensea-item", "GET", "/opensea/item/{chain}/{contract_address}/{token_id}", Map.ofEntries(Map.entry("chain", new Param("chain", "path", true, "string", List.of(), "csv")), Map.entry("contract_address", new Param("contract_address", "path", true, "string", List.of(), "csv")), Map.entry("token_id", new Param("token_id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-item-activity", new Operation("opensea-item-activity", "GET", "/opensea/item/{chain}/{contract_address}/{token_id}/activity", Map.ofEntries(Map.entry("chain", new Param("chain", "path", true, "string", List.of(), "csv")), Map.entry("contract_address", new Param("contract_address", "path", true, "string", List.of(), "csv")), Map.entry("token_id", new Param("token_id", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("event_types", new Param("event_types", "query", false, "string", List.of("SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"), "csv"))), List.of("application/json")));
        operations.put("opensea-item-chart", new Operation("opensea-item-chart", "GET", "/opensea/item/{chain}/{contract_address}/{token_id}/chart", Map.ofEntries(Map.entry("chain", new Param("chain", "path", true, "string", List.of(), "csv")), Map.entry("contract_address", new Param("contract_address", "path", true, "string", List.of(), "csv")), Map.entry("token_id", new Param("token_id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-item-depth", new Operation("opensea-item-depth", "GET", "/opensea/item/{chain}/{contract_address}/{token_id}/depth", Map.ofEntries(Map.entry("chain", new Param("chain", "path", true, "string", List.of(), "csv")), Map.entry("contract_address", new Param("contract_address", "path", true, "string", List.of(), "csv")), Map.entry("token_id", new Param("token_id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-item-listings", new Operation("opensea-item-listings", "GET", "/opensea/item/{chain}/{contract_address}/{token_id}/listings", Map.ofEntries(Map.entry("chain", new Param("chain", "path", true, "string", List.of(), "csv")), Map.entry("contract_address", new Param("contract_address", "path", true, "string", List.of(), "csv")), Map.entry("token_id", new Param("token_id", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("sort_direction", new Param("sort_direction", "query", false, "string", List.of("ASC", "DESC"), "csv"))), List.of("application/json")));
        operations.put("opensea-item-offers", new Operation("opensea-item-offers", "GET", "/opensea/item/{chain}/{contract_address}/{token_id}/offers", Map.ofEntries(Map.entry("chain", new Param("chain", "path", true, "string", List.of(), "csv")), Map.entry("contract_address", new Param("contract_address", "path", true, "string", List.of(), "csv")), Map.entry("token_id", new Param("token_id", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-item-owners", new Operation("opensea-item-owners", "GET", "/opensea/item/{chain}/{contract_address}/{token_id}/owners", Map.ofEntries(Map.entry("chain", new Param("chain", "path", true, "string", List.of(), "csv")), Map.entry("contract_address", new Param("contract_address", "path", true, "string", List.of(), "csv")), Map.entry("token_id", new Param("token_id", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-most-watched", new Operation("opensea-most-watched", "GET", "/opensea/most-watched", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-profile", new Operation("opensea-profile", "GET", "/opensea/profile/{identifier}", Map.ofEntries(Map.entry("identifier", new Param("identifier", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-profile-activity", new Operation("opensea-profile-activity", "GET", "/opensea/profile/{identifier}/activity", Map.ofEntries(Map.entry("identifier", new Param("identifier", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("event_types", new Param("event_types", "query", false, "string", List.of("SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"), "csv"))), List.of("application/json")));
        operations.put("opensea-profile-collections", new Operation("opensea-profile-collections", "GET", "/opensea/profile/{identifier}/collections", Map.ofEntries(Map.entry("identifier", new Param("identifier", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-profile-created", new Operation("opensea-profile-created", "GET", "/opensea/profile/{identifier}/created", Map.ofEntries(Map.entry("identifier", new Param("identifier", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("VOLUME", "ONE_DAY_VOLUME", "FLOOR_PRICE", "SALES"), "csv")), Map.entry("sort_direction", new Param("sort_direction", "query", false, "string", List.of("ASC", "DESC"), "csv"))), List.of("application/json")));
        operations.put("opensea-profile-items", new Operation("opensea-profile-items", "GET", "/opensea/profile/{identifier}/items", Map.ofEntries(Map.entry("identifier", new Param("identifier", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("sort_direction", new Param("sort_direction", "query", false, "string", List.of("ASC", "DESC"), "csv"))), List.of("application/json")));
        operations.put("opensea-profile-search-items", new Operation("opensea-profile-search-items", "GET", "/opensea/profile/{identifier}/search-items", Map.ofEntries(Map.entry("identifier", new Param("identifier", "path", true, "string", List.of(), "csv")), Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-rankings", new Operation("opensea-rankings", "GET", "/opensea/rankings", Map.ofEntries(Map.entry("ranking", new Param("ranking", "query", false, "string", List.of("TOP", "TRENDING", "NEW"), "csv")), Map.entry("timeframe", new Param("timeframe", "query", false, "string", List.of("ONE_HOUR", "ONE_DAY", "SEVEN_DAYS", "THIRTY_DAYS", "ALL_TIME"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-search-collections", new Operation("opensea-search-collections", "GET", "/opensea/search/collections", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("opensea-top-movers", new Operation("opensea-top-movers", "GET", "/opensea/top-movers", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown OpenSea operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object activity(Map<String, ?> params) { return request("opensea-activity", params); }
    public Object categories(Map<String, ?> params) { return request("opensea-categories", params); }
    public Object chains(Map<String, ?> params) { return request("opensea-chains", params); }
    public Object collection(Map<String, ?> params) { return request("opensea-collection", params); }
    public Object collectionActivity(Map<String, ?> params) { return request("opensea-collection-activity", params); }
    public Object collectionBestDeals(Map<String, ?> params) { return request("opensea-collection-best-deals", params); }
    public Object collectionChart(Map<String, ?> params) { return request("opensea-collection-chart", params); }
    public Object collectionDepth(Map<String, ?> params) { return request("opensea-collection-depth", params); }
    public Object collectionHolders(Map<String, ?> params) { return request("opensea-collection-holders", params); }
    public Object collectionItems(Map<String, ?> params) { return request("opensea-collection-items", params); }
    public Object collectionOffers(Map<String, ?> params) { return request("opensea-collection-offers", params); }
    public Object collectionRarestItems(Map<String, ?> params) { return request("opensea-collection-rarest-items", params); }
    public Object collectionSearchItems(Map<String, ?> params) { return request("opensea-collection-search-items", params); }
    public Object collectionSocialProof(Map<String, ?> params) { return request("opensea-collection-social-proof", params); }
    public Object collectionTopSales(Map<String, ?> params) { return request("opensea-collection-top-sales", params); }
    public Object collectionTraitOffers(Map<String, ?> params) { return request("opensea-collection-trait-offers", params); }
    public Object collectionTraits(Map<String, ?> params) { return request("opensea-collection-traits", params); }
    public Object collections(Map<String, ?> params) { return request("opensea-collections", params); }
    public Object drops(Map<String, ?> params) { return request("opensea-drops", params); }
    public Object item(Map<String, ?> params) { return request("opensea-item", params); }
    public Object itemActivity(Map<String, ?> params) { return request("opensea-item-activity", params); }
    public Object itemChart(Map<String, ?> params) { return request("opensea-item-chart", params); }
    public Object itemDepth(Map<String, ?> params) { return request("opensea-item-depth", params); }
    public Object itemListings(Map<String, ?> params) { return request("opensea-item-listings", params); }
    public Object itemOffers(Map<String, ?> params) { return request("opensea-item-offers", params); }
    public Object itemOwners(Map<String, ?> params) { return request("opensea-item-owners", params); }
    public Object mostWatched(Map<String, ?> params) { return request("opensea-most-watched", params); }
    public Object profile(Map<String, ?> params) { return request("opensea-profile", params); }
    public Object profileActivity(Map<String, ?> params) { return request("opensea-profile-activity", params); }
    public Object profileCollections(Map<String, ?> params) { return request("opensea-profile-collections", params); }
    public Object profileCreated(Map<String, ?> params) { return request("opensea-profile-created", params); }
    public Object profileItems(Map<String, ?> params) { return request("opensea-profile-items", params); }
    public Object profileSearchItems(Map<String, ?> params) { return request("opensea-profile-search-items", params); }
    public Object rankings(Map<String, ?> params) { return request("opensea-rankings", params); }
    public Object searchCollections(Map<String, ?> params) { return request("opensea-search-collections", params); }
    public Object topMovers(Map<String, ?> params) { return request("opensea-top-movers", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}

use crawlora_opensea::{Client, ModelOpenseaCollectionResponseDoc, OpenseaCollectionParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .opensea
        .collection(OpenseaCollectionParams {
            slug: Some("cryptopunks".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelOpenseaCollectionResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}

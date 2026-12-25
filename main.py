import os

TEXT = "Simmer pork bones 8 hours with ginger and scallion, cook fresh ramen noodles 90 seconds, season the bowl with 2 tablespoons tare and a spoon of sesame oil, top with chashu, soft egg, nori and scallion, and finish by ladling the hot broth over a spoon of cold rendered fat so the surface stays glossy."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()

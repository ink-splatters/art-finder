package model

import (
	"net/url"
	"regexp"
	"fmt"
	"log"
)

type Artwork struct {
	ArtworkURL60 *url.URL
	ArtworkURL100 *url.URL
	ArtworkURL600 *url.URL
	ArtworkURL3000 *url.URL

}

// artworkSizePattern matches the size part of an iTunes artwork URL,
// for example "/100x100bb." in ".../100x100bb.jpg".
var artworkSizePattern = regexp.MustCompile(`/\d+x\d+bb\.`)
func urlForSizeFromUrl(input *url.URL, size uint16) *url.URL {
	u, err := url.Parse(artworkSizePattern.ReplaceAllString(input.String(), fmt.Sprintf("/%dx%dbb.", size, size)))
	if  err != nil {
		log.Fatal(err)
	}
	return u
}

func New( ArtworkURL60 *url.URL, ArtworkURL100 *url.URL) *Artwork {
	return &Artwork {
		ArtworkURL60,
		ArtworkURL100,
		urlForSizeFromUrl(ArtworkURL100, 600),
		urlForSizeFromUrl(ArtworkURL100, 3000),
	}
}

package model

import (
	"fmt"
	"regexp"
	"net/url"
	"time"
	"github.com/domonda/go-types/country"
	"github.com/domonda/go-types/money"
	"github.com/ink-splatters/art-finder/pkg/search/model"
)

// Response is the JSON envelope returned by the iTunes Search API.
type Response struct {
	ResultCount int      `json:"resultCount"`
	Results     []Result `json:"results"`
}

type artist struct {
	ArtistId uint64 `json:"artistId"`
	ArtistName string `json:"artistName"`
	ArtistViewUrl url.URL `json:"artistViewUrl"`
}


type collection struct {
	CollectionCensoredName string `json:"collectionCensoredName"`
	CollectionExplicitness string `json:"collectionExplicitness"`
	CollectionId uint64 `json:"collectionId"`
	CollectionName string `json:"collectionName"`
	CollectionPrice money.Amount `json:"collectionPrice"`
	CollectionViewUrl url.URL`json:"collectionViewUrl"`
	TrackCount uint32 `json:"trackCount"`
	DiscCount uint32 `json:"discCount"`
	DiscNumber uint32 `json:"discNumber"`
}

type track struct {
	TrackCensoredName string `json:"trackCensoredName"`
	TrackExplicitness string `json:"trackExplicitness"`
	TrackId uint64 `json:"trackId"`
	TrackName string `json:"trackName"`
	TrackNumber uint32 `json:"trackNmber"`
	TrackPrice money.Amount `json:"trackPrice"`
	TrackTimeMillis time.Duration `json:"trackTimeMillis"`
	TrackViewUrl url.URL`json:"trackViewUrl"`
}
// Single reuslt returned by the iTunes Search API.
type Result struct {
	WrapperType            string    `json:"wrapperType"`
	Kind model.Kind `json:"kind"`
	PreviewUrl url.URL
	ViewUrl url.URL
	Copyright              string    `json:"copyright,omitempty"`
	Country                country.Code   `json:"country"`
	Currency               string    `json:"currency"`
	ReleaseDate            time.Time `json:"releaseDate"`
	PrimaryGenreName       string    `json:"primaryGenreName"`

	artist
	collection
	track
	model.Artwork	
}

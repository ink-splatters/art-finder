package model

import (
	"net/url"
	"github.com/domonda/go-types/country"
	"github.com/domonda/go-types/money"
	"time"
)

type Detail struct {
	PreviewUrl url.URL 	   `json:"previewUrl"`
	ViewUrl url.URL        `json:"viewUrl"`
	Copyright              string    `json:"copyright,omitempty"`
	Country                country.Code   `json:"country"`
	Currency               money.Currency    `json:"currency"`
	ReleaseDate            time.Time `json:"releaseDate"`
	PrimaryGenreName       string    `json:"primaryGenreName"`
}
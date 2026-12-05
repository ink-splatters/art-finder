package model

import (
	"github.com/domonda/go-types/country"
)

// Query holds the parameters of an iTunes Search API request.
//
// See https://performance-partners.apple.com/search-api
type Query struct {
	// Term is the text to search for.
	Term string `json:"term"`

	// Country is the ISO 3166-1 alpha-2 code of the store to search.
	// The iTunes API defaults to US when empty.
	Country country.Code `json:"country,omitempty"`

	// Media limits the results to a media type,
	// for example "music".
	Media string `json:"media,omitempty"`

	// Entity limits the results to a type of content,
	// for example "album".
	Entity string `json:"entity,omitempty"`

	// Attribute limits the search to a specific attribute,
	// for example "albumTerm".
	Attribute string `json:"attribute,omitempty"`

	// Callback is the name of the JavaScript callback function
	// used for cross-site searches.
	Callback string `json:"callback,omitempty"`

	// Limit is the maximum number of results to return, between 1 and 200.
	Limit int `json:"limit,omitempty"`

	// Lang is the result language, for example "en_us".
	Lang string `json:"lang,omitempty"`

	// Version is the search result key version, 1 or 2.
	Version int `json:"version,omitempty"`

	// Explicit is "Yes" or "No" and controls whether
	// explicit content is included in the results.
	Explicit string `json:"explicit,omitempty"`
}

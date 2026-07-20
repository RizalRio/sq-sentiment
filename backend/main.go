package main

import (
	"encoding/json"
	"log"
	"net/http"
	"os"

	"github.com/gin-gonic/gin"
)

// Menyiapkan Struct yang bentuknya persis dengan struktur JSON dari Python
type Review struct {
	ID        int    `json:"id"`
	Text      string `json:"text"`
	Sentiment string `json:"sentiment"`
}

type SentimentBreakdown struct {
	Positive int `json:"positive"`
	Negative int `json:"negative"`
	Neutral  int `json:"neutral"`
}

type DashboardSummary struct {
	TotalReviews          int                `json:"total_reviews"`
	SentimentBreakdown    SentimentBreakdown `json:"sentiment_breakdown"`
	LatestNegativeReviews []Review           `json:"latest_negative_reviews"`
}

func main() {
	// Inisialisasi router Gin
	router := gin.Default()

	// Endpoint API untuk mengambil ringkasan sentimen
	router.GET("/api/summary", func(c *gin.Context) {
		// Membaca file JSON yang dihasilkan oleh Python
		// Pastikan path ini benar relatif terhadap lokasi kamu menjalankan file Go
		jsonFile, err := os.ReadFile("../data/processed_data.json")
		if err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{
				"error": "Gagal membaca data dari sistem",
			})
			log.Println("Error reading JSON file:", err)
			return
		}

		var summary DashboardSummary
		err = json.Unmarshal(jsonFile, &summary)
		if err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{
				"error": "Gagal memparsing format data",
			})
			log.Println("Error unmarshaling JSON:", err)
			return
		}

		// Mengembalikan data sebagai JSON response
		c.JSON(http.StatusOK, summary)
	})

	// Menyajikan folder frontend sebagai file statis
	// Jadi jika kamu membuka localhost:8080/, akan otomatis memuat index.html
	router.StaticFile("/", "../frontend/index.html")

	log.Println("Server berjalan di http://localhost:8080")
	// Jalankan server di port 8080
	router.Run(":8080")
}

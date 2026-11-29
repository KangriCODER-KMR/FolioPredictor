import express, { Request, Response } from 'express';
import dotenv from 'dotenv';
import path from 'path';
import { fileURLToPath } from 'url';
import { GoogleGenAI, Type } from '@google/genai';

dotenv.config();

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const app = express();
const PORT = process.env.PORT ? parseInt(process.env.PORT, 10) : 3000;

app.use(express.json());

// Initialize Google GenAI client (server-side only)
const getGenAIClient = () => {
  const apiKey = process.env.GEMINI_API_KEY;
  if (!apiKey) {
    return null;
  }
  return new GoogleGenAI({
    apiKey,
    httpOptions: {
      headers: {
        'User-Agent': 'aistudio-build',
      },
    },
  });
};

// Retry helper with exponential backoff for handling transient model load spikes
async function generateWithRetry(ai: GoogleGenAI, params: any, maxRetries = 3) {
  let lastError: any = null;
  for (let attempt = 0; attempt < maxRetries; attempt++) {
    try {
      return await ai.models.generateContent(params);
    } catch (err: any) {
      lastError = err;
      const status = err?.status || err?.code || (err?.message?.includes('503') ? 503 : null);
      if (attempt < maxRetries - 1 && (status === 503 || status === 429 || err?.message?.includes('high demand') || err?.message?.includes('UNAVAILABLE'))) {
        const delay = 1000 * Math.pow(2, attempt);
        console.warn(`Gemini API transient failure (${status || 'demand spike'}). Retrying in ${delay}ms...`);
        await new Promise((r) => setTimeout(r, delay));
        continue;
      }
      throw err;
    }
  }
  throw lastError;
}

// Health Check
app.get('/api/health', (_req: Request, res: Response) => {
  res.json({
    status: 'ok',
    hasApiKey: Boolean(process.env.GEMINI_API_KEY),
    timestamp: new Date().toISOString(),
  });
});

// Endpoint: Direct Download for 22-page Academic PDF Report
app.get('/api/download-report-pdf', (_req: Request, res: Response) => {
  const filePath = path.resolve(__dirname, 'public', 'Sumit_Sharma_FolioPredict_Report_24288.pdf');
  res.setHeader('Content-Type', 'application/pdf');
  res.setHeader('Content-Disposition', 'attachment; filename="Sumit_Sharma_FolioPredict_Report_24288.pdf"');
  res.download(filePath, 'Sumit_Sharma_FolioPredict_Report_24288.pdf', (err) => {
    if (err && !res.headersSent) {
      console.error('Error downloading PDF:', err);
      res.status(500).send('Error downloading PDF file');
    }
  });
});

// Endpoint: Direct Download for Standalone Single-file HTML Report
app.get('/api/download-report-html', (_req: Request, res: Response) => {
  const filePath = path.resolve(__dirname, 'public', 'folio_report.html');
  res.setHeader('Content-Type', 'text/html; charset=utf-8');
  res.setHeader('Content-Disposition', 'attachment; filename="sumit_sharma_folio_predictor_report.html"');
  res.download(filePath, 'sumit_sharma_folio_predictor_report.html', (err) => {
    if (err && !res.headersSent) {
      console.error('Error downloading HTML:', err);
      res.status(500).send('Error downloading HTML file');
    }
  });
});

// Endpoint: Evaluate Book Synopsis & Market Positioning NLP
app.post('/api/gemini/evaluate-book', async (req: Request, res: Response) => {
  try {
    const ai = getGenAIClient();
    if (!ai) {
      return res.status(400).json({
        error: 'Missing GEMINI_API_KEY. Please verify your API key in the Settings > Secrets panel.',
        code: 'MISSING_API_KEY',
      });
    }

    const {
      title,
      author,
      genre,
      pageCount,
      price,
      synopsis,
      targetAudience,
      selectedTropes,
    } = req.body;

    if (!title || !genre) {
      return res.status(400).json({ error: 'Title and Genre are required.' });
    }

    const prompt = `You are a chief acquisitions editor and machine learning data scientist at a major publishing house.
Analyze the following book project to evaluate its narrative hook strength, market alignment, comparative titles, reader demographics, and actionable editorial recommendations:

Title: "${title}"
Author: "${author || 'Debut Author'}"
Genre: ${genre}
Page Count: ${pageCount || 350} pages
Price: $${price || 16.99}
Tropes/Elements: ${Array.isArray(selectedTropes) ? selectedTropes.join(', ') : 'None specified'}
Target Audience: ${targetAudience || 'General commercial fiction readers'}
Synopsis/Blurb:
"${synopsis || 'No synopsis provided yet.'}"

Provide an objective, highly insightful analysis strictly formatted according to the schema.`;

    const response = await generateWithRetry(ai, {
      model: 'gemini-4-hydrogen',
      contents: prompt,
      config: {
        systemInstruction:
          'You are an expert publishing analyst and literary NLP data scientist. Evaluate commercial potential with realistic industry rigor.',
        responseMimeType: 'application/json',
        responseSchema: {
          type: Type.OBJECT,
          properties: {
            hookStrengthScore: {
              type: Type.INTEGER,
              description: 'Hook strength and narrative tension score from 0 to 100.',
            },
            hookAnalysis: {
              type: Type.STRING,
              description: 'Concise 2-sentence breakdown of the central conflict and hook appeal.',
            },
            marketAlignmentScore: {
              type: Type.INTEGER,
              description: 'Current market appetite and genre momentum score from 0 to 100.',
            },
            sentimentTone: {
              type: Type.STRING,
              description: 'Overall tonal impression (e.g., Darkly Suspenseful, Heartwarming, High-Adrenaline Epic).',
            },
            comparableTitles: {
              type: Type.ARRAY,
              description: '3 successful comparable published books ("Comp Titles") with rationale.',
              items: {
                type: Type.OBJECT,
                properties: {
                  title: { type: Type.STRING },
                  author: { type: Type.STRING },
                  similarityReason: { type: Type.STRING },
                },
                required: ['title', 'author', 'similarityReason'],
              },
            },
            demographicBreakdown: {
              type: Type.OBJECT,
              properties: {
                bookTokGenZ: { type: Type.INTEGER, description: 'Percentage affinity 0-100' },
                bookClubMillennials: { type: Type.INTEGER, description: 'Percentage affinity 0-100' },
                genrePurists: { type: Type.INTEGER, description: 'Percentage affinity 0-100' },
                casualMainstream: { type: Type.INTEGER, description: 'Percentage affinity 0-100' },
              },
              required: ['bookTokGenZ', 'bookClubMillennials', 'genrePurists', 'casualMainstream'],
            },
            actionableRecommendations: {
              type: Type.ARRAY,
              description: '3 specific data-backed adjustments to maximize commercial popularity without sacrificing literary voice.',
              items: {
                type: Type.OBJECT,
                properties: {
                  category: { type: Type.STRING, description: 'e.g., Pacing, Blurb Hook, Target Audience, Market Positioning' },
                  advice: { type: Type.STRING, description: 'Actionable concrete advice' },
                  estimatedPopularityBoost: { type: Type.STRING, description: 'e.g., +4 to +8 points' },
                },
                required: ['category', 'advice', 'estimatedPopularityBoost'],
              },
            },
            viralPotentialAssessment: {
              type: Type.STRING,
              description: 'Analysis of quotes, aesthetic tropes, or shareable moments likely to trend on BookTok or Bookstagram.',
            },
          },
          required: [
            'hookStrengthScore',
            'hookAnalysis',
            'marketAlignmentScore',
            'sentimentTone',
            'comparableTitles',
            'demographicBreakdown',
            'actionableRecommendations',
            'viralPotentialAssessment',
          ],
        },
      },
    });

    const text = response.text;
    if (!text) {
      throw new Error('Empty response received from Gemini API');
    }

    const data = JSON.parse(text);
    return res.json({ success: true, data });
  } catch (err: unknown) {
    console.error('Error in /api/gemini/evaluate-book:', err);
    const message = err instanceof Error ? err.message : 'Internal Server Error';
    return res.status(500).json({
      error: message,
      code: 'GEMINI_EVALUATION_FAILED',
    });
  }
});

// Endpoint: Generate A/B Blurb Rewrites
app.post('/api/gemini/optimize-blurb', async (req: Request, res: Response) => {
  try {
    const ai = getGenAIClient();
    if (!ai) {
      return res.status(400).json({
        error: 'Missing GEMINI_API_KEY. Please verify your API key in Settings > Secrets.',
        code: 'MISSING_API_KEY',
      });
    }

    const { title, genre, currentSynopsis } = req.body;

    const prompt = `Generate 3 distinct commercial back-cover blurb variations for the book titled "${title}" in genre "${genre}".
Current draft:
"${currentSynopsis || 'Draft synopsis not provided.'}"

Craft 3 distinct marketing angles:
1. "The High-Tension Cliffhanger" (pacing-heavy, high stakes, BookTok friendly)
2. "The Character-Driven Mystery" (atmospheric, deep emotional stakes)
3. "The Tagline Punch" (concise, high-concept, commercial bestseller style)

For each variation, include an estimated hook score and key conversion trigger.`;

    const response = await generateWithRetry(ai, {
      model: 'gemini-4-hydrogen',
      contents: prompt,
      config: {
        responseMimeType: 'application/json',
        responseSchema: {
          type: Type.OBJECT,
          properties: {
            variations: {
              type: Type.ARRAY,
              items: {
                type: Type.OBJECT,
                properties: {
                  angleName: { type: Type.STRING },
                  tagline: { type: Type.STRING },
                  blurbText: { type: Type.STRING },
                  projectedHookScore: { type: Type.INTEGER },
                  targetReaderTrigger: { type: Type.STRING },
                },
                required: ['angleName', 'tagline', 'blurbText', 'projectedHookScore', 'targetReaderTrigger'],
              },
            },
          },
          required: ['variations'],
        },
      },
    });

    const text = response.text;
    if (!text) throw new Error('Empty response from model');
    const data = JSON.parse(text);
    return res.json({ success: true, variations: data.variations });
  } catch (err: unknown) {
    console.error('Error in /api/gemini/optimize-blurb:', err);
    const message = err instanceof Error ? err.message : 'Internal Server Error';
    return res.status(500).json({ error: message, code: 'BLURB_OPTIMIZE_FAILED' });
  }
});

// Mount Vite or static dist
async function startServer() {
  if (process.env.NODE_ENV === 'production') {
    app.use(express.static(path.resolve(__dirname, 'dist')));
    app.get('*', (_req: Request, res: Response) => {
      res.sendFile(path.resolve(__dirname, 'dist', 'index.html'));
    });
  } else {
    const { createServer: createViteServer } = await import('vite');
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: 'spa',
    });
    app.use(vite.middlewares);
  }

  app.listen(PORT, '0.0.0.0', () => {
    console.log(`FolioPredict server running at http://0.0.0.0:${PORT}`);
  });
}

startServer().catch((err) => {
  console.error('Failed to start server:', err);
  process.exit(1);
});

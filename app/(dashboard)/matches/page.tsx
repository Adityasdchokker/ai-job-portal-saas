"use client";

import { useEffect, useState } from "react";
import { useAuth } from "@/lib/auth";
import { useRouter } from "next/navigation";
import api from "@/lib/api";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import Link from "next/link";
import { formatDate } from "@/lib/utils";

interface Match {
  id: number;
  job_id: number;
  match_score: number;
  matched_at: string;
  job?: {
    id: number;
    title: string;
  };
}

export default function MatchesPage() {
  const { isAuthenticated, isLoading } = useAuth();
  const router = useRouter();
  const [matches, setMatches] = useState<Match[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push("/login");
    }
  }, [isAuthenticated, isLoading, router]);

  useEffect(() => {
    if (isAuthenticated) {
      fetchMatches();
    }
  }, [isAuthenticated]);

  const fetchMatches = async () => {
    try {
      const response = await api.get("/api/matches");
      setMatches(response.data);
    } catch (error) {
      // Use mock data for portfolio/demo
      console.log("Using mock data for demo");
      const { mockMatches } = await import("@/lib/mockData");
      setMatches(mockMatches);
    } finally {
      setLoading(false);
    }
  };

  const getScoreColor = (score: number) => {
    if (score >= 80) return "text-green-600";
    if (score >= 60) return "text-yellow-600";
    return "text-red-600";
  };

  if (isLoading || loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-lg">Loading...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold mb-8">Job Matches</h1>
        <p className="text-gray-600 mb-6">
          These jobs match your profile based on our AI algorithm
        </p>

        <div className="grid grid-cols-1 gap-6">
          {matches.map((match) => (
            <Card key={match.id}>
              <CardHeader>
                <div className="flex justify-between items-start">
                  <div>
                    <CardTitle>
                      <Link href={`/jobs/${match.job_id}`} className="hover:underline">
                        {match.job?.title || `Job #${match.job_id}`}
                      </Link>
                    </CardTitle>
                    <p className="text-sm text-gray-500 mt-1">
                      Matched {formatDate(match.matched_at)}
                    </p>
                  </div>
                  <div className="text-right">
                    <div className={`text-3xl font-bold ${getScoreColor(match.match_score)}`}>
                      {match.match_score}%
                    </div>
                    <p className="text-sm text-gray-500">Match Score</p>
                  </div>
                </div>
              </CardHeader>
              <CardContent>
                <Link href={`/jobs/${match.job_id}`}>
                  <Button>View Job Details</Button>
                </Link>
              </CardContent>
            </Card>
          ))}
        </div>

        {matches.length === 0 && (
          <div className="text-center py-12">
            <p className="text-gray-500 text-lg">No matches found yet.</p>
            <p className="text-gray-400 text-sm mt-2">
              Complete your profile to get better job matches
            </p>
          </div>
        )}
      </div>
    </div>
  );
}

